# Agentic RAG System

An end-to-end **Agentic Retrieval-Augmented Generation (RAG)** system built with **LangGraph**, **LangChain**, **Google Gemini**, **ChromaDB**, **FastAPI**, and **Streamlit**.

## Features
- **Grounded Document Q&A:** Retrieves relevant context from `.txt` and `.pdf` documents indexed in ChromaDB using `gemini-embedding-001`.
- **Agentic Tool Routing:** Dynamically decides when to query the knowledge base, run arithmetic via a calculator tool, or answer directly using `gemini-3.5-flash-lite`.
- **Multi-Turn Conversation Memory:** Persists session-scoped chat history (`session_id`) using LangGraph's `MemorySaver`.
- **REST API & Interactive Web UI:** Includes a FastAPI backend (`/chat` and `/ingest`) with Swagger docs and a Streamlit frontend for chatting and uploading new documents.

## Project Structure
```text
agentic-rag-system/
├── data/
│   └── sample_docs/       # Place .txt and .pdf knowledge base files here
├── src/
│   ├── agent.py           # LangGraph agent, tools, and MemorySaver setup
│   ├── api.py             # FastAPI endpoints (/chat, /ingest)
│   ├── config.py          # Environment & model configuration
│   └── ingest.py          # Document chunking and ChromaDB indexing
├── tests/                 # Automated pytest test suite
├── ui.py                  # Streamlit chat and document upload frontend
├── .env                   # API keys and runtime configuration (not tracked in Git)
└── requirements.txt       # Python dependencies