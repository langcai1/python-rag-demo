import chromadb

from app.config import settings
from app.schemas import DocumentChunk


class ChromaVectorStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(
            path=settings.chroma_path
        )

    def reset_collection(self):
        """
        开发阶段使用：每次重新入库前清空旧 collection。
        """
        try:
            self.client.delete_collection(
                name=settings.chroma_collection
            )
        except Exception:
            pass

        return self.client.get_or_create_collection(
            name=settings.chroma_collection
        )

    def get_collection(self):
        return self.client.get_or_create_collection(
            name=settings.chroma_collection
        )

    def add_chunks(
        self,
        chunks: list[DocumentChunk],
        embeddings: list[list[float]],
    ) -> None:
        if len(chunks) != len(embeddings):
            raise ValueError("chunks 数量和 embeddings 数量不一致")

        collection = self.get_collection()

        collection.add(
            ids=[chunk.chunk_id for chunk in chunks],
            documents=[chunk.content for chunk in chunks],
            metadatas=[
                {
                    "source": chunk.source,
                    "chunk_id": chunk.chunk_id,
                }
                for chunk in chunks
            ],
            embeddings=embeddings,
        )

    def search(
        self,
        query_embedding: list[float],
        top_k: int = 3,
    ):
        collection = self.get_collection()

        return collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            include=["documents", "metadatas", "distances"],
        )