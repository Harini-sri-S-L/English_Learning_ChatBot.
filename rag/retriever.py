
from rag.embeddings import (
    get_client,
    create_embedding,
    COLLECTION_NAME
)


TOP_K = 3


def retrieve_documents(query, top_k=TOP_K):

    # Validate the user's question
    query = query.strip()

    if not query:
        raise ValueError("Question cannot be empty.")

    # Connect to Qdrant Cloud
    client = get_client()

    # Prepare the question for cloud embedding
    query_embedding = create_embedding(query)

    # Search for similar vectors
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding,
        limit=top_k,
        with_payload=True
    )

    retrieved_documents = []

    # Extract useful information
    for point in results.points:

        payload = point.payload or {}

        retrieved_documents.append({
            "id": str(point.id),
            "score": point.score,
            "source": payload.get("source", ""),
            "heading": payload.get("heading", ""),
            "text": payload.get("text", "")
        })

    return retrieved_documents


def main():

    print("=" * 50)
    print("SEMANTIC RETRIEVAL TEST")
    print("=" * 50)

    while True:

        query = input(
            "\nEnter your English question (or exit): "
        ).strip()

        if query.lower() == "exit":
            print("\nRetrieval test completed!")
            break

        if not query:
            print("Please enter a valid question.")
            continue

        print("\nSearching knowledge base...\n")

        documents = retrieve_documents(query)

        if not documents:
            print("No relevant documents found.")
            continue

        for index, document in enumerate(documents, start=1):

            print("=" * 50)
            print(f"RESULT {index}")
            print("=" * 50)

            print(f"Source: {document['source']}")
            print(f"Topic: {document['heading']}")
            print(f"Similarity score: {document['score']:.4f}")

            print("\nRetrieved content:")
            print(document["text"])


if __name__ == "__main__":
    main()
