"""Assemble the RAG chain (retriever → prompt → LLM → parser)."""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import (
    RunnablePassthrough,
    RunnableParallel,
    RunnableSequence,
)
from langchain_core.output_parsers import StrOutputParser
from langchain_core.vectorstores import VectorStoreRetriever

from app.config import OPENAI_API_KEY, LLM_BASE_URL, LLM_MODEL


# ── Prompt ────────────────────────────────────────────────────────────────────
RAG_PROMPT = PromptTemplate(
    template="""
You are a helpful assistant.
Answer ONLY from the provided transcript context.
If the context is insufficient, just say you don't know.

{context}
Question: {question}
""",
    input_variables=["context", "question"],
)


def _format_docs(docs) -> str:
    """Join retrieved documents into a single context string."""
    return "\n\n".join(doc.page_content for doc in docs)


def get_llm() -> ChatOpenAI:
    """Return a configured ChatOpenAI client pointing at OpenRouter."""
    return ChatOpenAI(
        openai_api_key=OPENAI_API_KEY,
        openai_api_base=LLM_BASE_URL,
        model=LLM_MODEL,
    )


def build_chain(retriever: VectorStoreRetriever) -> RunnableSequence:
    """Build the full RAG chain.

    Args:
        retriever: A LangChain retriever (e.g. from ``get_retriever``).

    Returns:
        A ``RunnableSequence`` that accepts a question string and returns
        the LLM answer.
    """
    llm = get_llm()
    return (
        RunnableParallel(
            context=retriever | _format_docs,
            question=RunnablePassthrough(),
        )
        | RAG_PROMPT
        | llm
        | StrOutputParser()
    )
