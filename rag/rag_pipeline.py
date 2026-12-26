
from rag.retriever import retrieve_documents
from rag.generator import generate_answer


TOP_K = 3


def build_context(documents):

    context_parts = []

    for index, document in enumerate(documents, start=1):

        context_part = (
            f"Learning Material {index}\n"
            f"Source: {document['source']}\n"
            f"Topic: {document['heading']}\n\n"
            f"{document['text']}"
        )

        context_parts.append(context_part)

    return "\n\n--------------------\n\n".join(
        context_parts
    )


def ask_tutor(question, top_k=TOP_K):

    question = question.strip()

    if not question:
        raise ValueError("Question cannot be empty.")

    # Step 1: Retrieve relevant learning materials
    documents = retrieve_documents(
        question,
        top_k=top_k
    )

    # Step 2: Handle missing learning materials
    if not documents:

        return {
            "question": question,
            "answer": (
                "I could not find relevant learning "
                "materials for your question."
            ),
            "sources": []
        }

    # Step 3: Build the learning context
    context = build_context(documents)

    # Step 4: Generate an AI response
    answer = generate_answer(
        question=question,
        context=context
    )

    # Step 5: Collect source information
    sources = []

    for document in documents:

        sources.append({
            "source": document["source"],
            "heading": document["heading"],
            "score": document["score"]
        })

    # Step 6: Return the final result
    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }


def main():

    print("=" * 60)
    print("AI ENGLISH TUTOR - RAG PIPELINE")
    print("=" * 60)

    print("\nAsk me anything about English learning!")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "exit":

            print("\nThank you for learning English!")
            break

        if not question:

            print("Please enter a valid question.")
            continue

        print("\nRetrieving learning materials...")
        print("Generating AI response...\n")

        try:

            result = ask_tutor(question)

            print("=" * 60)
            print("AI ENGLISH TUTOR")
            print("=" * 60)

            print(result["answer"])

            print("\n" + "-" * 60)
            print("RETRIEVED LEARNING SOURCES")
            print("-" * 60)

            for index, source in enumerate(
                result["sources"],
                start=1
            ):

                print(f"\nSource {index}:")
                print(f"File: {source['source']}")
                print(f"Topic: {source['heading']}")
                print(
                    f"Similarity: {source['score']:.4f}"
                )

        except Exception as error:

            print(
                f"\nUnable to generate an answer: "
                f"{type(error).__name__}"
            )

            print("Please check your connection or API quota.")


if __name__ == "__main__":
    main()
