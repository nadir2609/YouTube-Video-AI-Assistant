"""Build a retriever from a FAISS vector store."""

from langchain_core.vectorstores import VectorStoreRetriever
from langchain_community.vectorstores import FAISS

from app.config import SEARCH_TYPE, SEARCH_K


def get_retriever(
    vector_store: FAISS,
    search_type: str | None = None,
    k: int | None = None,
) -> VectorStoreRetriever:
    """Wrap a vector store into a LangChain retriever.

    Args:
        vector_store: An initialised FAISS store.
        search_type: Override for ``config.SEARCH_TYPE`` (e.g. ``"mmr"``).
        k: Override for ``config.SEARCH_K``.

    Returns:
        A ``VectorStoreRetriever`` ready to plug into a chain.
    """
    return vector_store.as_retriever(
        search_type=search_type or SEARCH_TYPE,
        search_kwargs={"k": k or SEARCH_K},
    )
