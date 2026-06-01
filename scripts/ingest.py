"""
Load business knowledge from data/ into Pinecone.

Run from project root:
    python scripts/ingest.py
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from backend.config import KNOWLEDGE_FILE
from backend.services.knowledge import clear_index, upsert_documents

load_dotenv()


def load_documents() -> list[Document]:
    text = KNOWLEDGE_FILE.read_text(encoding="utf-8")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=400,
        chunk_overlap=80,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    return splitter.split_documents(
        [Document(page_content=text, metadata={"source": KNOWLEDGE_FILE.name})]
    )


def main() -> None:
    if not KNOWLEDGE_FILE.exists():
        raise FileNotFoundError(f"Missing knowledge file: {KNOWLEDGE_FILE}")

    docs = load_documents()
    clear_index()
    count = upsert_documents(docs)
    print(f"Indexed {count} chunks from {KNOWLEDGE_FILE.name} into Pinecone.")


if __name__ == "__main__":
    main()
