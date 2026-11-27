import os
import requests
import streamlit as st

API_URL = "http://127.0.0.1:8001"
DATA_DIR = "data/sample_docs"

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
            try:
                res = requests.post(f"{API_URL}/ingest", timeout=60)
                if res.status_code == 200:
                    st.success("Files uploaded and indexed into ChromaDB!")
                else:
                    st.error(f"Ingestion failed: {res.text}")
            except Exception as e:
                st.error(f"Could not connect to API on port 8001: {e}")
        else:
            st.warning("Select at least one .txt or .pdf file first.")

    if st.button("Re-Index Existing Folder", use_container_width=True):
        try:
            res = requests.post(f"{API_URL}/ingest", timeout=60)
            if res.status_code == 200:
                st.success("Knowledge base updated!")
            else:
                st.error(f"Error: {res.text}")
        except Exception as e:
            st.error(f"Could not connect to API on port 8001: {e}")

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
            try:
                response = requests.post(
                    f"{API_URL}/chat",
                    json={"query": prompt, "session_id": session_id},
                    timeout=60,
                )
                if response.status_code == 200:
                    answer = response.json()["answer"]
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                else:
                    st.error(f"API Error ({response.status_code}): {response.text}")
            except Exception as e:
                st.error(f"Connection failed. Make sure Uvicorn is running on port 8001.\n\nDetails: {e}")