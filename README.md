# Code Nexus GymBot

Code Nexus GymBot is a Retrieval-Augmented Generation (RAG) AI assistant built for gym management. It reads local policy and equipment manuals and provides instant, accurate answers to gym members and staff using a fast Large Language Model.

## Project Architecture

This project is divided into a modular Python backend and a React frontend.

* **Backend:** Built with FastAPI, LangChain, and FAISS. It ingests PDF documents, chunks the text, creates mathematical embeddings using HuggingFace, and retrieves relevant context to feed into the Groq API (Llama 3.1).
* **Frontend:** A responsive chat interface built with React, Vite, and Bootstrap.

## Tech Stack

* **LLM:** Groq API (Llama-3.1-8b-instant)
* **Embeddings:** HuggingFace (`all-MiniLM-L6-v2`) via `sentence-transformers`
* **Vector Database:** FAISS (Facebook AI Similarity Search)
* **Backend Framework:** FastAPI / Python
* **Frontend Framework:** React / Vite / Bootstrap

## Folder Structure

```text
nexus-gymbot/
├── backend/
│   ├── data/                   # Place your source PDFs here
│   ├── src/                    # Modular RAG pipeline
│   │   ├── data_loader.py      # PDF parsing
│   │   ├── embedding.py        # Text chunking and embedding
│   │   ├── search.py           # LLM chaining and retrieval
│   │   └── vector_store.py     # FAISS database management
│   ├── main.py                 # FastAPI application
│   ├── requirements.txt        
│   └── .env                    # Environment variables (Groq API Key)
└── frontend/                   
    ├── src/
    │   ├── App.jsx             # Main chat interface
    │   └── main.jsx
    └── package.json