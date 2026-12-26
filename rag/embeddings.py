
import os
from pathlib import Path

from dotenv import load_dotenv
from qdrant_client import QdrantClient, models


BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")

MODEL_NAME = "sentence-transformers/all-minilm-l6-v2"

COLLECTION_NAME = "english_knowledge"


def get_client():
    return QdrantClient(
        url=os.getenv("QDRANT_URL"),
        api_key=os.getenv("QDRANT_API_KEY"),
        cloud_inference=True,
        timeout=60
    )


def create_embedding(text):
    return models.Document(
        text=text,
        model=MODEL_NAME
    )


def main():
    client = get_client()

    print("=" * 50)
    print("CLOUD EMBEDDING TEST")
    print("=" * 50)

    test_text = "I am learning English."

    print(f"\nModel: {MODEL_NAME}")
    print(f"Input text: {test_text}")

    # Test cloud inference without inserting data
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=create_embedding(test_text),
        limit=1
    )

    print("\nCloud inference query successful!")
    print(f"Results found: {len(results.points)}")
    print("Expected vector dimensions: 384")


if __name__ == "__main__":
    main()
