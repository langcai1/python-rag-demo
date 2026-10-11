from fastapi import FastAPI

from app.config import settings
from app.schemas import AgentResponse, ChatRequest, ChatResponse
from app.services.agent_service import AgentService
from app.services.rag_service import RagService

app = FastAPI(
    title=settings.app_name,
    description="Python RAG Demo API",
    version="0.4.0",
)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "app": settings.app_name,
        "env": settings.app_env,
        "llm_model": settings.llm_model,
        "llm_base_url": settings.llm_base_url,
        "has_llm_api_key": bool(settings.llm_api_key),
        "embedding_model": settings.embedding_model,
        "embedding_base_url": settings.embedding_base_url,
        "has_embedding_api_key": bool(settings.embedding_api_key),
        "chroma_path": settings.chroma_path,
        "chroma_collection": settings.chroma_collection,
    }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    rag_service = RagService()

    return rag_service.answer(
        question=request.message,
        top_k=3,
    )
@app.post("/agent-chat", response_model=AgentResponse)
def agent_chat(request: ChatRequest):
    agent_service = AgentService()

    return agent_service.answer(
        message=request.message,
    )