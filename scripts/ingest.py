from app.services.document_service import build_chunks_from_markdown
from app.services.embedding_service import EmbeddingService
from app.services.vector_store_service import ChromaVectorStore


def main():
    print("开始读取 Markdown 并切分 Chunk...")

    chunks = build_chunks_from_markdown(
        data_dir="data",
        max_chars=500,
        overlap=80,
    )

    print(f"共生成 {len(chunks)} 个 Chunk")

    if not chunks:
        print("没有可入库的 Chunk，请检查 data/ 目录")
        return

    print("开始调用通义 Embedding API...")

    embedding_service = EmbeddingService()
    texts = [chunk.content for chunk in chunks]
    embeddings = embedding_service.embed_texts(texts)

    print(f"共生成 {len(embeddings)} 条向量")

    print("开始写入 Chroma 向量库...")

    vector_store = ChromaVectorStore()
    vector_store.reset_collection()
    vector_store.add_chunks(
        chunks=chunks,
        embeddings=embeddings,
    )

    print("入库完成")
    print("向量库目录：storage/chroma")
    print("Collection：street_lamp_docs")


if __name__ == "__main__":
    main()