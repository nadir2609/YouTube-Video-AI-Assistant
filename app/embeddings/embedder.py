"""Create embedding instances for vectorisation."""

from langchain_huggingface import HuggingFaceEndpointEmbeddings

from app.config import EMBEDDING_MODEL, HUGGINGFACE_API_KEY


def get_embeddings() -> HuggingFaceEndpointEmbeddings:
    """Return a configured HuggingFace embedding model.

    Uses the Inference API endpoint so no local GPU is required.
    """
    return HuggingFaceEndpointEmbeddings(
        model=EMBEDDING_MODEL,
        huggingfacehub_api_token=HUGGINGFACE_API_KEY,
    )
