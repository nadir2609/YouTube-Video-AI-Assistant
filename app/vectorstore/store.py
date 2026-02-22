"""FAISS vector store — build, persist, and load."""

import os

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings

from app.config import VECTORDB_DIR


def build_vector_store(
    documents: list[Document],
    embeddings: Embeddings,
    *,
    persist: bool = True,
    index_name: str = "index",
) -> FAISS:
    """Create a FAISS vector store from documents and optionally save to disk.

    Args:
        documents: Chunked LangChain Document objects.
        embeddings: Embedding model instance.
        persist: Whether to save the index under ``data/vectordb/``.
        index_name: Sub-folder name for the persisted index.

    Returns:
        A ready-to-query ``FAISS`` vector store.
    """
    store = FAISS.from_documents(documents, embeddings)
    if persist:
        save_path = os.path.join(VECTORDB_DIR, index_name)
        os.makedirs(save_path, exist_ok=True)
        store.save_local(save_path)
    return store


def load_vector_store(
    embeddings: Embeddings,
    index_name: str = "index",
) -> FAISS:
    """Load a previously persisted FAISS index from disk.

    Args:
        embeddings: The same embedding model used during creation.
        index_name: Sub-folder name used when the index was saved.

    Returns:
        ``FAISS`` vector store ready for retrieval.

    Raises:
        FileNotFoundError: If the index directory does not exist.
    """
    save_path = os.path.join(VECTORDB_DIR, index_name)
    if not os.path.isdir(save_path):
        raise FileNotFoundError(f"No persisted index found at {save_path}")
    return FAISS.load_local(save_path, embeddings, allow_dangerous_deserialization=True)
