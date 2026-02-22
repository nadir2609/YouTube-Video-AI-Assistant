"""Streamlit chat interface for YouTube RAG Q&A."""

import streamlit as st

from app.loaders.youtube_loader import download_subtitles
from app.processing.text_splitter import split_text
from app.embeddings.embedder import get_embeddings
from app.vectorstore.store import build_vector_store, load_vector_store
from app.rag.retriever import get_retriever
from app.rag.qa_chain import build_chain


def render() -> None:
    """Render the full Streamlit chat UI."""
    st.set_page_config(page_title="YouTube RAG Chat", page_icon="▶️")
    st.title("▶️ YouTube RAG Chat")
    st.caption(
        "Ask questions about any YouTube video — answers grounded in the transcript."
    )

    # ── Sidebar: video input ──────────────────────────────────────────────
    with st.sidebar:
        st.header("Video Setup")
        video_url = st.text_input(
            "YouTube URL", placeholder="https://www.youtube.com/watch?v=..."
        )
        process_btn = st.button("Load & Index Video", type="primary")

    # ── Session state ─────────────────────────────────────────────────────
    if "chain" not in st.session_state:
        st.session_state.chain = None
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # ── Process video on button click ─────────────────────────────────────
    if process_btn and video_url:
        with st.spinner("Downloading transcript…"):
            text = download_subtitles(video_url)  # Already clean text

        with st.spinner("Chunking & embedding…"):
            chunks = split_text(text)
            embeddings = get_embeddings()
            store = build_vector_store(chunks, embeddings, persist=True)
            retriever = get_retriever(store)
            st.session_state.chain = build_chain(retriever)

        st.session_state.messages = []
        st.sidebar.success("Video indexed! Ask away 👇")

    # ── Chat history ──────────────────────────────────────────────────────
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # ── User input ────────────────────────────────────────────────────────
    if user_input := st.chat_input("Ask a question about the video…"):
        if st.session_state.chain is None:
            st.error("Please load a video first using the sidebar.")
            return

        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Thinking…"):
                answer = st.session_state.chain.invoke(user_input)
            st.markdown(answer)

        st.session_state.messages.append({"role": "assistant", "content": answer})
