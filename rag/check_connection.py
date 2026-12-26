import os
from pathlib import Path

from dotenv import load_dotenv
from qdrant_client import QdrantClient


def main():
    # Load credentials from the .env file
    env_path = Path(__file__).resolve().parent.parent / ".env"
    load_dotenv(env_path)

    # Read Qdrant credentials
    qdrant_url = os.getenv("QDRANT_URL")
    qdrant_api_key = os.getenv("QDRANT_API_KEY")

    # Check whether credentials are available
    if not qdrant_url or not qdrant_api_key:
        raise ValueError("Qdrant credentials are missing.")

    # Connect to Qdrant Cloud
    client = QdrantClient(
        url=qdrant_url,
        api_key=qdrant_api_key,
        timeout=30
    )

    # Retrieve available collections
    collections = client.get_collections()

    print("Successfully connected to Qdrant Cloud!")
    print("Available collections:")
    print(collections)


if __name__ == "__main__":
    main()
