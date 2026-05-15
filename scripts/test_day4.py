from app.services.rag_service import RagService


def main():
    question = "告警中心可以处理哪些异常？"

    rag_service = RagService()

    response = rag_service.answer(
        question=question,
        top_k=3,
    )

    print(f"问题：{question}")
    print("-" * 60)

    print("回答：")
    print(response.answer)
    print("-" * 60)

    print("来源：")
    for source in response.sources:
        print(f"chunk_id: {source.chunk_id}")
        print(f"source: {source.source}")
        print(f"distance: {source.distance}")
        print(f"score: {source.score}")
        print(f"content: {source.content[:150]}...")
        print("-" * 60)


if __name__ == "__main__":
    main()