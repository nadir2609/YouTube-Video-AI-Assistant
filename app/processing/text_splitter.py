"""Split transcript text into overlapping chunks."""

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from app.config import CHUNK_SIZE, CHUNK_OVERLAP


def split_text(text: str) -> list[Document]:
    """Split *text* into LangChain Documents using recursive character splitting.

    Args:
        text: The full transcript string.

    Returns:
        List of ``Document`` objects, each containing a chunk of text.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )
    return splitter.create_documents([text])
