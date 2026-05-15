from app.services.document_service import (
    build_chunks_from_markdown,
    save_chunks_to_json,
)


def main():
    chunks = build_chunks_from_markdown(
        data_dir="data",
        max_chars=300,
        overlap=50,
    )

    save_chunks_to_json(
        chunks=chunks,
        output_path="data/chunks.json",
    )

    print(f"共生成 {len(chunks)} 个 chunks")
    print("-" * 60)

    for chunk in chunks:
        print(f"chunk_id: {chunk.chunk_id}")
        print(f"source: {chunk.source}")
        print(f"content: {chunk.content[:120]}...")
        print("-" * 60)


if __name__ == "__main__":
    main()