from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str


class DocumentChunk(BaseModel):
    chunk_id: str
    source: str
    content: str


class SourceChunk(BaseModel):
    chunk_id: str
    source: str
    content: str
    distance: float | None = None
    score: float | None = None


class ChatResponse(BaseModel):
    answer: str
    source: str = "rag"
    sources: list[SourceChunk] = Field(default_factory=list)