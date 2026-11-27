"""LangGraph / LangChain ReAct Agent orchestration."""
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from src.config import settings
from src.indexing.tools import get_all_tools

SYSTEM_PROMPT = """You are an intelligent Research & Knowledge Assistant.
1. Always check `knowledge_base_search` first when asked about internal documents, policies, or specific uploaded files.
2. If the local knowledge base lacks the answer or requires real-time info, use `web_search`.
3. Use `calculate_expression` for exact numerical math.
4. Cite your sources clearly (mention whether info came from local documents or web search).
"""

def build_agent():
   llm = ChatGoogleGenerativeAI(
    model=settings.llm_model,
    google_api_key=settings.google_api_key,
    temperature=0,
    max_retries=1,
    timeout=30,
    )
   tools = get_all_tools()
   memory = MemorySaver()
    
   return create_react_agent(
        model=llm,
        tools=tools,
        prompt=SYSTEM_PROMPT,
        checkpointer=memory
    )

agent_executor = build_agent()

def ask_agent(query: str, thread_id: str = "default_session") -> str:
    config = {"configurable": {"thread_id": thread_id}}
    result = agent_executor.invoke(
        {"messages": [("user", query)]},
        config=config
    )
    content = result["messages"][-1].content
    if isinstance(content, list):
        return "".join(
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in content
        )
    return str(content)