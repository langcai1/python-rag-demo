from app.services.agent_service import AgentService


QUESTIONS = [
    "今天有哪些异常？",
    "设备 SL-001 当前状态怎么样？",
    "设备 SL-036 有什么问题？",
    "今天告警汇总情况如何？",
]


def main():
    agent_service = AgentService()

    for question in QUESTIONS:
        print("=" * 80)
        print(f"问题：{question}")
        print("-" * 80)

        response = agent_service.answer(question)

        print("回答：")
        print(response.answer)

        print("\n工具调用：")
        if response.tool_call:
            print(f"tool_name: {response.tool_call.tool_name}")
            print(f"arguments: {response.tool_call.arguments}")
            print(f"result: {response.tool_call.result}")
        else:
            print("未调用工具")

        print()


if __name__ == "__main__":
    main()