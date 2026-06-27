# 📚 AI Documentation Assistant (RAG Chatbot)

An end-to-end Retrieval-Augmented Generation (RAG) chatbot that answers user questions from multiple PDF documents using semantic search and Groq LLM.

The application extracts text from PDFs, performs OCR for scanned pages, creates embeddings using HuggingFace models, stores them in ChromaDB, retrieves the most relevant chunks, and generates accurate answers with source citations.

---

## 🚀 Features

- 📄 Multiple PDF document ingestion
- 🖼 OCR support for scanned PDFs (Tesseract)
- ✂ Intelligent document chunking
- 🧠 HuggingFace Embeddings (BAAI/bge-small-en-v1.5)
- 🗂 Chroma Vector Database
- 🔍 Semantic Search
- 🤖 Groq Llama 3.3 LLM
- 📑 Source citations with page numbers
- ⚡ FastAPI backend
- 💻 Streamlit frontend
- ⚡ Average response time around 2 seconds

---

## 🛠 Tech Stack

- Python
- FastAPI
- Streamlit
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Groq API
- PyMuPDF
- Tesseract OCR
- Pillow


---


---

# Installation

### Clone Repository

```bash
git clone https://github.com/Arnav0824/rag-chatbot.git

cd rag-chatbot
```

---

### Create Virtual Environment

```bash
python -m venv venv
```

Windows

```bash
venv\Scripts\activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Configure Environment Variables

Create a `.env` file.

```text
GROQ_API_KEY=your_groq_api_key
```

---

# Build Vector Database

Place your PDF documents inside the `data` folder.

Run

```bash
python -m app.ingest
```

The ingestion pipeline will:

- Read all PDFs
- Extract native text
- Perform OCR for scanned pages
- Split documents into chunks
- Generate embeddings
- Store vectors inside ChromaDB

---

# Run FastAPI

```bash
uvicorn app.main:app --reload
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

# Run Streamlit

```bash
streamlit run streamlit_app.py
```

---

# Sample Question

```
What is Deep Learning?
```

Example Response

```
Deep learning is characterized by models learning multiple layers of transformations from data.

Source:
deep_dive_into_dl.pdf
Page 67
```

---

# Screenshots

## Home

(Add Screenshot)

---

## Question Answering

(Add Screenshot)

---

## Swagger API

(Add Screenshot)

---

## Ingestion Pipeline

(Add Screenshot)

---

# Future Improvements

- Hybrid Search (BM25 + Dense Retrieval)
- Cross Encoder Re-ranking
- Multi-user Authentication
- PDF Upload from UI
- Docker Deployment
- Kubernetes Deployment
- Redis Cache
- Conversation Memory

---

# Author

**Arnav Singh**

AI/ML Engineer
