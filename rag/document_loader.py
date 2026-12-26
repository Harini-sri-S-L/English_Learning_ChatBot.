
from pathlib import Path


# Locate the main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Locate the knowledge base folder
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"


def load_documents():
    documents = []

    # Check whether the knowledge base folder exists
    if not KNOWLEDGE_BASE_DIR.exists():
        raise FileNotFoundError(
            "Knowledge base folder not found."
        )

    # Find all Markdown files
    markdown_files = sorted(
        KNOWLEDGE_BASE_DIR.glob("*.md")
    )

    if not markdown_files:
        raise ValueError("No Markdown files found.")

    # Read each Markdown file
    for file_path in markdown_files:

        content = file_path.read_text(
            encoding="utf-8"
        ).strip()

        # Skip empty files
        if not content:
            print(f"Skipping empty file: {file_path.name}")
            continue

        document = {
            "source": file_path.name,
            "content": content
        }

        documents.append(document)

    return documents


def main():
    documents = load_documents()

    print("=" * 50)
    print("DOCUMENT LOADER")
    print("=" * 50)

    print(f"\nTotal documents loaded: {len(documents)}\n")

    for document in documents:
        print(f"Source: {document['source']}")
        print(f"Characters: {len(document['content'])}")
        print(f"Words: {len(document['content'].split())}")
        print("-" * 50)

    if documents:
        print("\nDocuments loaded successfully!")
    else:
        print("\nNo non-empty documents loaded.")


if __name__ == "__main__":
    main()
