from app.services.embedding_service import EmbeddingService
from app.services.vector_store_service import ChromaVectorStore


def main():
    query = "告警中心可以处理哪些异常？"

    embedding_service = EmbeddingService()
    query_embedding = embedding_service.embed_query(query)

    vector_store = ChromaVectorStore()
    results = vector_store.search(
        query_embedding=query_embedding,
        top_k=3,
    )

    print(f"查询问题：{query}")
    print("-" * 60)

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]

    for index, document in enumerate(documents):
        metadata = metadatas[index]
        distance = distances[index]

        print(f"Top {index + 1}")
        print(f"chunk_id: {metadata.get('chunk_id')}")
        print(f"source: {metadata.get('source')}")
        print(f"distance: {distance}")
        print(f"content: {document}")
        print("-" * 60)


if __name__ == "__main__":
    main()