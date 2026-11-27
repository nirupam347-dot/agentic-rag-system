import os
import requests
import streamlit as st

# Bridge Streamlit Community Cloud Secrets to environment variables BEFORE importing src.*
try:
    for key, value in st.secrets.items():
        if isinstance(value, str):
            os.environ.setdefault(key, value)
except Exception:
    pass

from src.indexing.agent import ask_agent
from src.ingest import ingest_documents

API_URL = "http://127.0.0.1:8001"
DATA_DIR = "data/sample_docs"


def trigger_ingest() -> tuple[bool, str]:
    """Use local FastAPI backend if running; otherwise run ingest_documents() directly."""
    try:
        res = requests.post(f"{API_URL}/ingest", timeout=60)
        if res.status_code == 200:
            return True, "Knowledge base updated!"
        return False, f"Ingestion failed ({res.status_code}): {res.text}"
    except requests.exceptions.ConnectionError:
        try:
            ingest_documents()
            return True, "Knowledge base updated!"
        except Exception as e:
            return False, f"Ingestion error: {e}"
    except Exception as e:
        return False, f"Ingestion error: {e}"


def query_agent(prompt: str, session_id: str) -> tuple[bool, str]:
    """Use local FastAPI backend if running; otherwise call ask_agent() directly."""
    try:
        response = requests.post(
            f"{API_URL}/chat",
            json={"query": prompt, "session_id": session_id},
            timeout=60,
        )
        if response.status_code == 200:
            return True, response.json()["answer"]
        return False, f"API Error ({response.status_code}): {response.text}"
    except requests.exceptions.ConnectionError:
        try:
            raw_answer = ask_agent(prompt, thread_id=session_id)
            if isinstance(raw_answer, list):
                answer = "".join(
                    block.get("text", "") if isinstance(block, dict) else str(block)
                    for block in raw_answer
                )
            else:
                answer = str(raw_answer)
            return True, answer
        except Exception as e:
            return False, f"Agent error: {e}"
    except Exception as e:
        return False, f"Request error: {e}"


st.set_page_config(page_title="Agentic RAG Assistant", page_icon="🤖", layout="centered")
st.title("🤖 Agentic RAG Assistant")
st.caption("Ask questions grounded in your documents or perform policy calculations.")

# Sidebar: Session ID & Document Upload / Ingestion
with st.sidebar:
    st.header("Session & Knowledge Base")
    session_id = st.text_input("Session ID", value="user_1")

    st.divider()
    st.subheader("Upload New Documents")
    uploaded_files = st.file_uploader(
        "Upload .txt or .pdf files", type=["txt", "pdf"], accept_multiple_files=True
    )

    if st.button("Upload & Index Documents", use_container_width=True):
        if uploaded_files:
            os.makedirs(DATA_DIR, exist_ok=True)
            for file in uploaded_files:
                file_path = os.path.join(DATA_DIR, file.name)
                with open(file_path, "wb") as f:
                    f.write(file.getbuffer())
            ok, msg = trigger_ingest()
            if ok:
                st.success(f"Files uploaded and indexed into ChromaDB! ({msg})")
            else:
                st.error(msg)
        else:
            st.warning("Select at least one .txt or .pdf file first.")

    if st.button("Re-Index Existing Folder", use_container_width=True):
        ok, msg = trigger_ingest()
        if ok:
            st.success(msg)
        else:
            st.error(msg)

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render Previous Messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat Input Box
if prompt := st.chat_input("Ask a question about your documents..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching knowledge base & reasoning..."):
            ok, result = query_agent(prompt, session_id)
            if ok:
                st.markdown(result)
                st.session_state.messages.append({"role": "assistant", "content": result})
            else:
                st.error(result)