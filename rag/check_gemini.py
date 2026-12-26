
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


def main():

    print("=" * 50)
    print("GEMINI API CONNECTION TEST")
    print("=" * 50)

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key not found.")

    print("\nAPI key loaded successfully!")

    # Create Gemini client
    client = genai.Client(api_key=api_key)

    print("\nFetching available Gemini models...\n")

    count = 0

    # List available text generation models
    for model in client.models.list():

        actions = model.supported_actions or []

        if "generateContent" in actions:

            print(f"Model: {model.name}")
            print(f"Display name: {model.display_name}")
            print("-" * 50)

            count += 1

    print(f"\nTotal generation models: {count}")
    print("\nGemini API connection successful!")


if __name__ == "__main__":
    main()
