# AI-Powered PDF and Excel Chatbot

An AI-powered document chatbot built using Retrieval-Augmented Generation (RAG).

## Technologies Used

- Python
- Streamlit
- LangChain
- Ollama
- Llama 3.2
- Nomic Embeddings
- FAISS
- Pandas
- PyPDF

## Features

- Upload PDF documents
- Upload Excel documents
- Extract document information
- Generate text embeddings
- Store embeddings using FAISS
- Retrieve relevant information
- Generate answers using Llama 3.2
- Display document sources

## Architecture

PDF / Excel Upload → Document Processing → Text Splitting → Nomic Embeddings → FAISS → Llama 3.2 → AI Response

## Installation

### Requirements

- Python 3.10 or newer
- [Ollama for Windows](https://ollama.com/download)
- The `llama3.2` and `nomic-embed-text` Ollama models

### Windows setup

Open PowerShell in the project folder and run:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
ollama pull llama3.2
ollama pull nomic-embed-text
python -m unittest discover
python -m streamlit run app.py
```

The `.env` file contains local, non-secret settings for the Ollama URL, model names, and vector store folder. It is intentionally excluded from version control; `.env.example` is the shareable template. The app uses the same defaults if `.env` is absent.

Ollama for Windows normally starts its server automatically. Check it with `ollama list`; do not run `ollama serve` when the server is already listening on port `11434`. If Streamlit's default port `8501` is occupied, use `python -m streamlit run app.py --server.port 8502`.

Activate the virtual environment each time you open a new PowerShell terminal before running the app.