"""FastAPI REST endpoints."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.indexing.agent import ask_agent
from src.ingest import ingest_documents

app = FastAPI(title="Agentic RAG API", version="1.0.0")

class ChatRequest(BaseModel):
    query: str
    session_id: str = "user_1"

class ChatResponse(BaseModel):
    session_id: str
    answer: str

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        raw_answer = ask_agent(request.query, thread_id=request.session_id)
        if isinstance(raw_answer, list):
            answer = "".join(
                block.get("text", "") if isinstance(block, dict) else str(block)
                for block in raw_answer
                )
        else:
            answer = str(raw_answer)
        return ChatResponse(session_id=request.session_id, answer=answer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ingest")
async def trigger_ingestion():
    try:
        ingest_documents()
        return {"status": "success", "message": "Knowledge base updated."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))