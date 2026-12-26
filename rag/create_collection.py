import os
from pathlib import Path

from dotenv import load_dotenv
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams


def main():
    # Load credentials
    env_path = Path(__file__).resolve().parent.parent / ".env"
    load_dotenv(env_path)

    # Connect to Qdrant Cloud
    client = QdrantClient(
        url=os.environ["QDRANT_URL"],
        api_key=os.environ["QDRANT_API_KEY"],
        timeout=30
    )

    collection_name = "english_knowledge"

    # Create collection if it does not exist
    if not client.collection_exists(collection_name):
        client.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(
                size=384,
                distance=Distance.COSINE
            )
        )

        print("Collection created successfully!")

    else:
        print("Collection already exists!")

    # Display collection details
    info = client.get_collection(collection_name)

    print("Collection name:", collection_name)
    print("Collection status:", info.status)
    print("Total points:", info.points_count)


if __name__ == "__main__":
    main()
