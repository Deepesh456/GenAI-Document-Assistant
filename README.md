# 📄 GenAI Document Assistant (RAG Chatbot)

An intelligent **Retrieval-Augmented Generation (RAG)** application that enables users to upload PDF documents and ask natural language questions. The system leverages **Google Gemini 2.5 Flash**, **LangChain**, and **FAISS** to retrieve relevant document context and generate accurate, context-aware responses.

---

## 🚀 Features

- 📂 Upload one or multiple PDF documents
- 💬 Ask questions in natural language
- 🧠 AI-powered contextual answers using Google Gemini
- 🔍 Semantic similarity search with FAISS
- 📑 Automatic PDF text extraction and chunking
- ✨ Prompt-engineered responses to improve answer quality
- 🖥️ Interactive and user-friendly Streamlit interface

---

## 🏗️ System Architecture

```text
                  User Uploads PDF
                          │
                          ▼
                 PDF Text Extraction
                          │
                          ▼
                Split into Small Chunks
                          │
                          ▼
         Generate Embeddings (Google Gemini)
                          │
                          ▼
               Store in FAISS Vector Database
                          │
                          ▼
User Question ─────────────► Similarity Search
                                   │
                                   ▼
                           Relevant Chunks
                                   │
                                   ▼
                  Gemini LLM + Prompt Engineering
                                   │
                                   ▼
                           AI Generated Answer
                                   │
                                   ▼
                             Streamlit UI
```

---

## 🛠️ Tech Stack

### Programming Language
- Python

### Frameworks & Libraries
- LangChain
- Streamlit
- FAISS
- PyPDF
- python-dotenv

### Generative AI
- Google Gemini 2.5 Flash
- Google Generative AI Embeddings
- Retrieval-Augmented Generation (RAG)
- Prompt Engineering

---

## ⚙️ Workflow

1. Upload one or more PDF documents.
2. Extract text from the PDFs.
3. Split the content into manageable chunks.
4. Generate embeddings using Google Gemini.
5. Store embeddings in a FAISS vector database.
6. Accept user questions.
7. Retrieve the most relevant document chunks.
8. Generate context-aware responses using Gemini LLM.
9. Display the answer in the Streamlit interface.

---

## 📁 Project Structure

```
GenAI-Document-Assistant/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── utils/
│   ├── chatbot.py
│   ├── embeddings.py
│   ├── pdf_reader.py
│   ├── prompts.py
│   ├── splitter.py
│   └── vector_store.py
│
└── assets/
```

---

## 💻 Installation

### Clone the repository

```bash
git clone https://github.com/Deepesh456/GenAI-Document-Assistant.git
cd GenAI-Document-Assistant
```

### Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

Windows

```bash
.venv\Scripts\activate
```

Linux/macOS

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## 📈 Future Enhancements

- Chat history and memory
- Support for Word and PowerPoint documents
- Voice-based interaction
- Cloud deployment (AWS/GCP)
- User authentication
- Multi-language document support

---

## 🎯 Learning Outcomes

This project demonstrates practical experience in:

- Retrieval-Augmented Generation (RAG)
- Large Language Models (LLMs)
- LangChain
- Google Gemini API
- Embedding Generation
- Vector Databases (FAISS)
- Prompt Engineering
- Semantic Search
- Streamlit Application Development

---

## 👨‍💻 Author

**Deepeshkumar K**

📧 Email: deepeshkumark120@gmail.com

🔗 LinkedIn: https://www.linkedin.com/in/deepeshkumark

💻 GitHub: https://github.com/Deepesh456

🌐 Portfolio: https://deepesh456.github.io/My_Portfolio

---

⭐ If you found this project useful, consider giving it a **Star** on GitHub!
