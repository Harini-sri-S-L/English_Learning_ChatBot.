
import re
import uuid

from rag.document_loader import load_documents


MAX_WORDS = 100


def split_long_text(text, max_words=MAX_WORDS):
    words = text.split()

    if len(words) <= max_words:
        return [text]

    parts = []

    for start in range(0, len(words), max_words):
        part = " ".join(words[start:start + max_words])
        parts.append(part)

    return parts


def chunk_documents(documents):
    chunks = []

    for document in documents:

        source = document["source"]
        content = document["content"]

        # Split using Markdown level-two headings
        sections = re.split(
            r"(?m)^##\s+",
            content
        )

        for section in sections[1:]:

            section = section.strip()

            if not section:
                continue

            lines = section.splitlines()

            # First line contains the topic heading
            heading = lines[0].strip()

            # Remaining lines contain the lesson
            body = "\n".join(lines[1:]).strip()

            if not body:
                continue

            parts = split_long_text(body)

            for index, part in enumerate(parts):

                text = f"{heading}\n\n{part}"

                chunk_id = str(
                    uuid.uuid5(
                        uuid.NAMESPACE_URL,
                        f"{source}:{heading}:{index}"
                    )
                )

                chunk = {
                    "id": chunk_id,
                    "source": source,
                    "heading": heading,
                    "text": text,
                    "part": index + 1
                }

                chunks.append(chunk)

    return chunks


def main():
    documents = load_documents()
    chunks = chunk_documents(documents)

    print("=" * 50)
    print("TEXT CHUNKER")
    print("=" * 50)

    print(f"\nTotal documents: {len(documents)}")
    print(f"Total chunks created: {len(chunks)}")

    print("\nCHUNKS PER DOCUMENT")
    print("-" * 50)

    for document in documents:

        source = document["source"]

        count = sum(
            1 for chunk in chunks
            if chunk["source"] == source
        )

        print(f"{source}: {count} chunks")

    print("\nSAMPLE CHUNKS")
    print("=" * 50)

    for chunk in chunks[:3]:

        print(f"\nID: {chunk['id']}")
        print(f"Source: {chunk['source']}")
        print(f"Heading: {chunk['heading']}")
        print(f"Part: {chunk['part']}")
        print(f"Words: {len(chunk['text'].split())}")
        print(f"\nContent:\n{chunk['text']}")
        print("-" * 50)

    if chunks:
        print("\nText chunking completed successfully!")
    else:
        print("\nNo chunks were created.")


if __name__ == "__main__":
    main()
