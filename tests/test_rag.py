
import unittest
from unittest.mock import patch, MagicMock

from rag.document_loader import load_documents
from rag.chunker import chunk_documents, split_long_text
from rag.retriever import retrieve_documents
from rag.generator import generate_answer
from rag.rag_pipeline import build_context, ask_tutor


SAMPLE_DOCUMENT = {
    "id": "test-id",
    "source": "tenses.md",
    "heading": "Simple Past Tense",
    "text": "The simple past describes completed actions.",
    "score": 0.85
}


class TestDocumentLoader(unittest.TestCase):

    def test_load_documents(self):

        documents = load_documents()

        self.assertGreaterEqual(len(documents), 5)

    def test_document_structure(self):

        documents = load_documents()

        for document in documents:

            self.assertIn("source", document)
            self.assertIn("content", document)
            self.assertTrue(document["content"].strip())


class TestChunker(unittest.TestCase):

    def test_chunk_documents(self):

        documents = [
            {
                "source": "test.md",
                "content": (
                    "# English Grammar\n\n"
                    "## Simple Past Tense\n\n"
                    "Used for completed actions."
                )
            }
        ]

        chunks = chunk_documents(documents)

        self.assertEqual(len(chunks), 1)
        self.assertEqual(
            chunks[0]["heading"],
            "Simple Past Tense"
        )

    def test_chunk_structure(self):

        chunks = chunk_documents(load_documents())

        self.assertGreater(len(chunks), 0)

        for chunk in chunks:

            self.assertIn("id", chunk)
            self.assertIn("source", chunk)
            self.assertIn("heading", chunk)
            self.assertIn("text", chunk)
            self.assertIn("part", chunk)

    def test_split_long_text(self):

        text = " ".join(["English"] * 250)

        parts = split_long_text(text, max_words=100)

        self.assertEqual(len(parts), 3)

        for part in parts:

            self.assertLessEqual(
                len(part.split()),
                100
            )

    def test_chunk_ids_are_consistent(self):

        documents = load_documents()

        first = chunk_documents(documents)
        second = chunk_documents(documents)

        self.assertEqual(
            [chunk["id"] for chunk in first],
            [chunk["id"] for chunk in second]
        )


class TestRetriever(unittest.TestCase):

    def test_empty_query(self):

        with self.assertRaises(ValueError):

            retrieve_documents("   ")

    @patch("rag.retriever.create_embedding")
    @patch("rag.retriever.get_client")
    def test_retrieve_documents(
        self,
        mock_get_client,
        mock_embedding
    ):

        mock_point = MagicMock()

        mock_point.id = "test-id"
        mock_point.score = 0.85

        mock_point.payload = {
            "source": "tenses.md",
            "heading": "Simple Past Tense",
            "text": "Used for completed actions."
        }

        mock_client = mock_get_client.return_value

        mock_client.query_points.return_value.points = [
            mock_point
        ]

        results = retrieve_documents(
            "What is simple past tense?"
        )

        self.assertEqual(len(results), 1)

        self.assertEqual(
            results[0]["heading"],
            "Simple Past Tense"
        )

        self.assertEqual(results[0]["score"], 0.85)

        mock_embedding.assert_called_once_with(
            "What is simple past tense?"
        )

        mock_client.query_points.assert_called_once()


class TestGenerator(unittest.TestCase):

    def test_empty_question(self):

        with self.assertRaises(ValueError):

            generate_answer("", "Learning context")

    def test_empty_context(self):

        answer = generate_answer(
            "What is grammar?",
            ""
        )

        self.assertIn(
            "could not find",
            answer.lower()
        )

    @patch("rag.generator.get_gemini_client")
    def test_generate_answer(self, mock_get_client):

        mock_client = mock_get_client.return_value

        mock_client.models.generate_content.return_value.text = (
            "The simple past describes completed actions."
        )

        answer = generate_answer(
            "What is simple past tense?",
            "Simple past describes completed actions."
        )

        self.assertIn("completed actions", answer)

        mock_client.models.generate_content.assert_called_once()
        mock_client.close.assert_called_once()

    @patch("rag.generator.get_gemini_client")
    def test_empty_api_response(self, mock_get_client):

        mock_client = mock_get_client.return_value

        mock_client.models.generate_content.return_value.text = ""

        with self.assertRaises(RuntimeError):

            generate_answer(
                "What is grammar?",
                "Grammar learning context"
            )

        mock_client.close.assert_called_once()

    @patch("rag.generator.get_gemini_client")
    def test_api_failure(self, mock_get_client):

        mock_client = mock_get_client.return_value

        mock_client.models.generate_content.side_effect = (
            RuntimeError("Simulated API failure")
        )

        with self.assertRaises(RuntimeError):

            generate_answer(
                "What is grammar?",
                "Grammar learning context"
            )

        mock_client.close.assert_called_once()


class TestRAGPipeline(unittest.TestCase):

    def test_build_context(self):

        context = build_context([SAMPLE_DOCUMENT])

        self.assertIn("tenses.md", context)
        self.assertIn("Simple Past Tense", context)
        self.assertIn("completed actions", context)

    def test_empty_question(self):

        with self.assertRaises(ValueError):

            ask_tutor("   ")

    @patch("rag.rag_pipeline.generate_answer")
    @patch("rag.rag_pipeline.retrieve_documents")
    def test_successful_pipeline(
        self,
        mock_retrieve,
        mock_generate
    ):

        mock_retrieve.return_value = [
            SAMPLE_DOCUMENT
        ]

        mock_generate.return_value = (
            "The simple past describes completed actions."
        )

        result = ask_tutor(
            "What is simple past tense?"
        )

        self.assertIn("answer", result)
        self.assertIn("sources", result)
        self.assertEqual(len(result["sources"]), 1)

        self.assertEqual(
            result["sources"][0]["source"],
            "tenses.md"
        )

        mock_retrieve.assert_called_once()
        mock_generate.assert_called_once()

    @patch("rag.rag_pipeline.generate_answer")
    @patch("rag.rag_pipeline.retrieve_documents")
    def test_no_retrieved_documents(
        self,
        mock_retrieve,
        mock_generate
    ):

        mock_retrieve.return_value = []

        result = ask_tutor("Unknown topic")

        self.assertEqual(result["sources"], [])

        self.assertIn(
            "could not find",
            result["answer"].lower()
        )

        mock_generate.assert_not_called()

    @patch("rag.rag_pipeline.retrieve_documents")
    def test_retrieval_failure(self, mock_retrieve):

        mock_retrieve.side_effect = RuntimeError(
            "Simulated Qdrant connection failure"
        )

        with self.assertRaises(RuntimeError):

            ask_tutor("What is grammar?")


if __name__ == "__main__":

    unittest.main()
