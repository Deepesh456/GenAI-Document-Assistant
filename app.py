import streamlit as st

from utils.pdf_reader import read_pdf
from utils.splitter import split_text
from utils.vector_store import create_vector_store, get_retriever
from utils.chatbot import create_rag_chain

import asyncio

try:
    asyncio.get_running_loop()
except RuntimeError:
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
# ------------------------------------------------
# Page Config
# ------------------------------------------------

st.set_page_config(
    page_title="GenAI Document Assistant",
    page_icon="📄",
    layout="wide"
)

# ------------------------------------------------
# Session State
# ------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "rag_chain" not in st.session_state:
    st.session_state.rag_chain = None

# ------------------------------------------------
# Sidebar
# ------------------------------------------------

with st.sidebar:

    st.title("📄 GenAI Document Assistant")

    uploaded_files = st.file_uploader(
        "Upload PDF Files",
        type="pdf",
        accept_multiple_files=True
    )

    if st.button("Process Documents"):

        if uploaded_files:

            with st.spinner("Reading PDFs..."):

                text = read_pdf(uploaded_files)

            with st.spinner("Splitting Text..."):

                chunks = split_text(text)

            with st.spinner("Creating Vector Store..."):

                vector_store = create_vector_store(chunks)

                retriever = get_retriever(vector_store)

                st.session_state.rag_chain = create_rag_chain(
                    retriever
                )

            st.success("Documents processed successfully!")

        else:

            st.warning("Please upload at least one PDF.")

    st.divider()

    if st.button("Reset Chat"):

        st.session_state.messages = []
        st.session_state.rag_chain = None
        st.rerun()

# ------------------------------------------------
# Main UI
# ------------------------------------------------

st.title("🤖 GenAI Document Assistant")

st.caption(
    "Google Gemini • LangChain • FAISS • RAG"
)

# ------------------------------------------------
# Display Chat History
# ------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ------------------------------------------------
# Chat Input
# ------------------------------------------------

question = st.chat_input(
    "Ask a question about your documents..."
)

if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        if st.session_state.rag_chain is None:

            answer = (
                "Please upload and process your PDF documents first."
            )

        else:

            with st.spinner("Thinking..."):

                response = st.session_state.rag_chain.invoke(
                    {
                        "input": question
                    }
                )

                answer = response["answer"]

        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )