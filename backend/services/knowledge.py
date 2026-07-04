"""Pinecone vector store: index management and similarity search (RAG)."""

import os
import time

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_pinecone import PineconeVectorStore
from pinecone import Pinecone, ServerlessSpec
from pinecone.exceptions import NotFoundException

from backend.config import EMBEDDING_DIMENSION, EMBEDDING_MODEL

load_dotenv()

INDEX_NAME = os.getenv("PINECONE_INDEX_NAME", "restaurant-support")


def get_embeddings() -> OpenAIEmbeddings:
    return OpenAIEmbeddings(model=EMBEDDING_MODEL)


def get_pinecone_client() -> Pinecone:
    api_key = os.getenv("PINECONE_API_KEY")
    if not api_key:
        raise ValueError("PINECONE_API_KEY is missing. Add it to your .env file.")
    return Pinecone(api_key=api_key)


def ensure_index_exists() -> None:
    pc = get_pinecone_client()
    if pc.has_index(INDEX_NAME):
        return

    cloud = os.getenv("PINECONE_CLOUD", "aws")
    region = os.getenv("PINECONE_REGION", "us-east-1")
    pc.create_index(
        name=INDEX_NAME,
        dimension=EMBEDDING_DIMENSION,
        metric="cosine",
        spec=ServerlessSpec(cloud=cloud, region=region),
    )

    while not pc.describe_index(INDEX_NAME).status.get("ready"):
        time.sleep(1)


def search_relevant_context(query: str, k: int = 4) -> str:
    """Return text chunks from Pinecone most similar to the user question."""
    ensure_index_exists()
    store = PineconeVectorStore(
        index_name=INDEX_NAME,
        embedding=get_embeddings(),
    )
    docs = store.similarity_search(query, k=k)
    if not docs:
        return ""
    return "\n\n".join(doc.page_content for doc in docs)


def clear_index() -> None:
    """Remove existing vectors before re-ingest. Skips empty indexes (no namespace yet)."""
    ensure_index_exists()
    index = get_pinecone_client().Index(INDEX_NAME)
    try:
        stats = index.describe_index_stats()
        if stats.total_vector_count == 0:
            return
        index.delete(delete_all=True)
    except NotFoundException:
        pass


def upsert_documents(documents: list[Document]) -> int:
    ensure_index_exists()
    PineconeVectorStore.from_documents(
        documents=documents,
        embedding=get_embeddings(),
        index_name=INDEX_NAME,
    )
    return len(documents)
