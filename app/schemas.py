from pydantic import BaseModel, Field
from typing import Any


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


class ToolCallInfo(BaseModel):
    tool_name: str
    arguments: dict[str, Any] = Field(default_factory=dict)
    result: dict[str, Any] = Field(default_factory=dict)


class AgentResponse(BaseModel):
    answer: str
    source: str = "tool-calling"
    tool_call: ToolCallInfo | None = None