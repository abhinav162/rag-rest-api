import sys
from pathlib import Path

from services.rag.rag_service import RAG

# Add project root to sys.path so that 'config' package can be found
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

rag = RAG()

def main():
    # Use project root relative path so the script works regardless of cwd
    # path = PROJECT_ROOT / "data" / "booksummaries.txt"
    path = PROJECT_ROOT / "data" / "sample.pdf"

    if path.exists():
        rag.create_book_embedding_store(str(path))
    else:
        print(f"File doesn't exist: {path}")

if __name__ == "__main__":
    main()
