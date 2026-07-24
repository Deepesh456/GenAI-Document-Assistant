import streamlit as st

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="GenAI Document Assistant",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# Sidebar
# -----------------------------
with st.sidebar:
    st.title("📄 Document Assistant")
    st.write("Upload PDF files and chat with them.")

    uploaded_file = st.file_uploader(
        "Choose a PDF",
        type=["pdf"]
    )

# -----------------------------
# Main Page
# -----------------------------
st.title("🤖 GenAI Document Assistant")

st.write(
    "Upload a PDF using the sidebar and ask questions about its content."
)

if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")