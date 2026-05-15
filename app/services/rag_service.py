from app.schemas import ChatResponse, SourceChunk
from app.services.embedding_service import EmbeddingService
from app.services.llm_service import LLMService
from app.services.vector_store_service import ChromaVectorStore


class RagService:
    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.vector_store = ChromaVectorStore()
        self.llm_service = LLMService()

    def retrieve(self, question: str, top_k: int = 3) -> list[SourceChunk]:
        """
        用户问题 -> Embedding -> Chroma TopK 检索
        """
        query_embedding = self.embedding_service.embed_query(question)

        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k,
        )

        documents = results.get("documents", [[]])[0] or []
        metadatas = results.get("metadatas", [[]])[0] or []
        distances = results.get("distances", [[]])[0] or []

        source_chunks: list[SourceChunk] = []

        for index, document in enumerate(documents):
            metadata = metadatas[index] if index < len(metadatas) else {}
            distance = distances[index] if index < len(distances) else None

            # Chroma 返回的是 distance，通常越小越相似。
            # 这里做一个简单 score，方便前端或调试展示。
            score = None
            if distance is not None:
                score = 1 / (1 + float(distance))

            source_chunks.append(
                SourceChunk(
                    chunk_id=str(metadata.get("chunk_id", "")),
                    source=str(metadata.get("source", "")),
                    content=document,
                    distance=float(distance) if distance is not None else None,
                    score=score,
                )
            )

        return source_chunks

    def build_prompt(
        self,
        question: str,
        source_chunks: list[SourceChunk],
    ) -> list[dict[str, str]]:
        """
        把检索到的 Chunk 注入 Prompt。
        """
        context = "\n\n".join(
            [
                f"[资料 {i + 1}]\n"
                f"来源：{chunk.source}\n"
                f"Chunk ID：{chunk.chunk_id}\n"
                f"内容：{chunk.content}"
                for i, chunk in enumerate(source_chunks)
            ]
        )

        system_prompt = (
            "你是一个企业级 RAG 问答助手。"
            "你必须优先依据给定的知识库资料回答问题。"
            "如果资料中没有明确答案，请说明“当前知识库中没有明确记录”。"
            "不要编造知识库中不存在的功能、接口、数据或配置。"
            "回答要准确、简洁、结构清晰。"
        )

        user_prompt = f"""
请根据下面的知识库资料回答用户问题。

【知识库资料】
{context}

【用户问题】
{question}

【回答要求】
1. 只能依据知识库资料回答。
2. 如果资料不足，请明确说明。
3. 不要编造接口、数据、功能或配置。
4. 回答最后简要列出依据来源。
"""

        return [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

    def answer(self, question: str, top_k: int = 3) -> ChatResponse:
        """
        完整 RAG 查询流程：
        用户问题 -> 检索 -> Prompt -> LLM -> answer + sources
        """
        source_chunks = self.retrieve(
            question=question,
            top_k=top_k,
        )

        if not source_chunks:
            return ChatResponse(
                answer="当前知识库中没有检索到相关资料，无法基于知识库回答该问题。",
                source="rag",
                sources=[],
            )

        messages = self.build_prompt(
            question=question,
            source_chunks=source_chunks,
        )

        answer = self.llm_service.chat(messages)

        return ChatResponse(
            answer=answer,
            source="rag",
            sources=source_chunks,
        )