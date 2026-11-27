# Agentic RAG System
[![CI](https://github.com/nirupam347-dot/agentic-rag-system/actions/workflows/ci.yml/badge.svg)](https://github.com/nirupam347-dot/agentic-rag-system/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_Workflow-1C3C3C)
![Gemini](https://img.shields.io/badge/Google_Gemini-API-8E75B2?logo=googlegemini&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-FF4B4B?logo=streamlit&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)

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
└── requirements.txt   # Python dependencies
```

## Live Demo

**[Launch Live App](https://agentic-rag-system-kxkappjrzlyumudcqnqk8bj.streamlit.app/)**

### Document Q&A in Action
![Live App Demo](assets/live-demo/live_app_demo_screen-1.png)

### Document Indexing
![Document Indexing](assets/document-indexing/index-img__1.png)