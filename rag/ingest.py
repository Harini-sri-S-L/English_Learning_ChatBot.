
from qdrant_client import models

from rag.document_loader import load_documents
from rag.chunker import chunk_documents
from rag.embeddings import (
    get_client,
    create_embedding,
    COLLECTION_NAME
)


BATCH_SIZE = 16


def main():

    print("=" * 50)
    print("KNOWLEDGE BASE INGESTION")
    print("=" * 50)

    # Connect to Qdrant Cloud
    client = get_client()

    print("\nConnected to Qdrant Cloud!")

    # Check whether the collection exists
    if not client.collection_exists(COLLECTION_NAME):
        raise ValueError(
            f"Collection {COLLECTION_NAME} does not exist."
        )

    # Load documents
    documents = load_documents()

    # Create text chunks
    chunks = chunk_documents(documents)

    total_chunks = len(chunks)

    print(f"\nTotal documents: {len(documents)}")
    print(f"Total chunks: {total_chunks}")

    if not chunks:
        raise ValueError("No chunks available for ingestion.")

    print("\nStarting ingestion...\n")

    uploaded = 0

    # Upload chunks in small batches
    for start in range(0, total_chunks, BATCH_SIZE):

        batch = chunks[start:start + BATCH_SIZE]

        points = []

        for chunk in batch:

            point = models.PointStruct(
                id=chunk["id"],
                vector=create_embedding(chunk["text"]),
                payload={
                    "source": chunk["source"],
                    "heading": chunk["heading"],
                    "text": chunk["text"],
                    "part": chunk["part"]
                }
            )

            points.append(point)

        # Generate embeddings and store points
        client.upsert(
            collection_name=COLLECTION_NAME,
            points=points,
            wait=True
        )

        uploaded += len(batch)

        print(f"Uploaded {uploaded}/{total_chunks} chunks")

    # Verify the number of stored points
    count_result = client.count(
        collection_name=COLLECTION_NAME,
        exact=True
    )

    # Retrieve one stored vector for verification
    sample = client.retrieve(
        collection_name=COLLECTION_NAME,
        ids=[chunks[0]["id"]],
        with_vectors=True,
        with_payload=True
    )

    if not sample:
        raise ValueError("Sample point could not be retrieved.")

    vector = sample[0].vector

    if not isinstance(vector, list) or len(vector) != 384:
        raise ValueError("Unexpected vector dimensions.")

    print("\n" + "=" * 50)
    print("INGESTION RESULTS")
    print("=" * 50)

    print(f"Collection: {COLLECTION_NAME}")
    print(f"Uploaded chunks: {uploaded}")
    print(f"Total stored points: {count_result.count}")
    print(f"Vector dimensions: {len(vector)}")

    if count_result.count != total_chunks:
        raise ValueError("Stored point count does not match chunk count.")

    print("\nKnowledge base ingestion successful!")


if __name__ == "__main__":
    main()
