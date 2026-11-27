"""RAG retriever tool & calculator."""
from langchain_core.tools import tool
from langchain_core.tools.retriever import create_retriever_tool
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from src.config import settings

def get_retriever_tool():
    embeddings = GoogleGenerativeAIEmbeddings(
    model=settings.embedding_model,
    google_api_key=settings.google_api_key,
)
    vectorstore = Chroma(
        persist_directory=settings.chroma_persist_dir,
        embedding_function=embeddings
    )
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
    
    return create_retriever_tool(
        retriever=retriever,
        name="knowledge_base_search",
        description=(
            "Search internal company/user documents and PDFs. "
            "Always use this tool first for domain-specific questions."
        )
    )

@tool
def calculate_expression(expression: str) -> str:
    """Safely evaluate basic arithmetic expressions (e.g., '245 * 1.18')."""
    allowed_chars = set("0123456789+-*/(). ")
    if not set(expression).issubset(allowed_chars):
        return "Error: Invalid characters in mathematical expression."
    try:
        return str(eval(expression, {"__builtins__": None}, {}))
    except Exception as e:
        return f"Calculation error: {e}"

def get_all_tools():
    return [get_retriever_tool(), calculate_expression]