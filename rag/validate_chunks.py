
import json
from tokenizers import Tokenizer

from rag.document_loader import load_documents
from rag.chunker import chunk_documents


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

MAX_TOKENS = 256


def main():

    print("=" * 50)
    print("CHUNK VALIDATION")
    print("=" * 50)

    print("\nLoading tokenizer...")

    # Load the pretrained tokenizer
    tokenizer = Tokenizer.from_pretrained(MODEL_NAME)

    # Disable truncation and padding through JSON configuration
    config = json.loads(tokenizer.to_str())
    config["truncation"] = None
    config["padding"] = None

    tokenizer = Tokenizer.from_str(json.dumps(config))

    print("Tokenizer loaded successfully!")

    # Load documents and create chunks
    documents = load_documents()
    chunks = chunk_documents(documents)

    oversized_chunks = []
    token_counts = []

    # Validate every chunk
    for chunk in chunks:

        encoded = tokenizer.encode(chunk["text"])
        token_count = len(encoded.ids)

        token_counts.append(token_count)

        if token_count > MAX_TOKENS:
            oversized_chunks.append({
                "source": chunk["source"],
                "heading": chunk["heading"],
                "tokens": token_count
            })

    # Display validation results
    print(f"\nTotal documents: {len(documents)}")
    print(f"Total chunks: {len(chunks)}")

    if not token_counts:
        raise ValueError("No chunks available for validation.")

    print(f"Minimum tokens: {min(token_counts)}")
    print(f"Maximum tokens: {max(token_counts)}")

    average = sum(token_counts) / len(token_counts)

    print(f"Average tokens: {average:.2f}")
    print(f"Oversized chunks: {len(oversized_chunks)}")

    # Check whether any chunks exceed the limit
    if oversized_chunks:

        print("\nChunks exceeding the token limit:")

        for chunk in oversized_chunks:
            print(
                f"{chunk['source']} | "
                f"{chunk['heading']} | "
                f"{chunk['tokens']} tokens"
            )

        print("\nChunk validation failed!")
        raise SystemExit(1)

    else:

        print("\nAll chunks are within the token limit!")
        print("Knowledge base is ready for ingestion.")


if __name__ == "__main__":
    main()
