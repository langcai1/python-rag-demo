from openai import OpenAI

from app.config import settings


class EmbeddingService:
    def __init__(self):
        if not settings.embedding_api_key:
            raise ValueError("缺少 EMBEDDING_API_KEY，请检查 .env")

        if not settings.embedding_base_url:
            raise ValueError("缺少 EMBEDDING_BASE_URL，请检查 .env")

        if not settings.embedding_model:
            raise ValueError("缺少 EMBEDDING_MODEL，请检查 .env")

        self.client = OpenAI(
            api_key=settings.embedding_api_key,
            base_url=settings.embedding_base_url,
        )
        self.model = settings.embedding_model

    def embed_texts(self, texts: list[str], batch_size: int = 10) -> list[list[float]]:
        """
        批量把文本转成向量。
        通义 Embedding 一次最多传 10 条，所以这里分批请求。
        """
        if not texts:
            return []

        all_embeddings: list[list[float]] = []

        for start in range(0, len(texts), batch_size):
            batch = texts[start:start + batch_size]

            print(f"正在生成 Embedding：{start + 1} - {start + len(batch)} / {len(texts)}")

            response = self.client.embeddings.create(
                model=self.model,
                input=batch,
                encoding_format="float",
            )

            batch_embeddings = [
                item.embedding
                for item in response.data
            ]

            all_embeddings.extend(batch_embeddings)

        return all_embeddings

    def embed_query(self, query: str) -> list[float]:
        vectors = self.embed_texts([query], batch_size=1)
        return vectors[0]