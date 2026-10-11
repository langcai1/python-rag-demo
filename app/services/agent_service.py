import json
import re
from typing import Any

from app.schemas import AgentResponse, ToolCallInfo
from app.services.llm_service import LLMService
from app.services.mock_tools import (
    get_alarm_summary,
    get_device_status,
    get_today_exceptions,
)


class AgentService:
    def __init__(self):
        self.llm_service = LLMService()

    def extract_device_id(self, message: str) -> str | None:
        """
        从用户问题中提取设备编号。
        示例：SL-001、SL-018、SL-036
        """
        match = re.search(r"\bSL-\d+\b", message, re.IGNORECASE)
        if match:
            return match.group(0).upper()
        return None

    def choose_tool(self, message: str) -> tuple[str | None, dict[str, Any]]:
        """
        简单工具选择逻辑。
        这里先用规则模拟 Agent 选择工具。
        后续可以升级为真正的 LLM function calling。
        """
        device_id = self.extract_device_id(message)

        if device_id:
            return "get_device_status", {"device_id": device_id}

        if "今天" in message and ("异常" in message or "告警" in message):
            return "get_today_exceptions", {}

        if "告警" in message and any(word in message for word in ["汇总", "概况", "统计", "数量"]):
            return "get_alarm_summary", {}

        if "异常" in message and any(word in message for word in ["汇总", "概况", "统计", "数量"]):
            return "get_alarm_summary", {}

        return None, {}

    def call_tool(self, tool_name: str, arguments: dict[str, Any]) -> dict[str, Any]:
        if tool_name == "get_today_exceptions":
            return get_today_exceptions()

        if tool_name == "get_device_status":
            return get_device_status(arguments["device_id"])

        if tool_name == "get_alarm_summary":
            return get_alarm_summary()

        raise ValueError(f"未知工具：{tool_name}")

    def build_messages(
        self,
        user_message: str,
        tool_name: str,
        tool_result: dict[str, Any],
    ) -> list[dict[str, str]]:
        tool_json = json.dumps(tool_result, ensure_ascii=False, indent=2)

        system_prompt = (
            "你是智慧路灯数字孪生管理平台的业务数据助手。"
            "你会根据工具返回的 JSON 数据，总结成简洁、准确的自然语言。"
            "不要编造工具结果中不存在的数据。"
            "如果工具结果显示未找到设备，要直接说明。"
        )

        user_prompt = f"""
用户问题：
{user_message}

已调用工具：
{tool_name}

工具返回 JSON：
{tool_json}

请根据工具结果回答用户问题。
回答要求：
1. 先给出结论。
2. 如有异常或告警，按条目列出关键设备、类型、等级和状态。
3. 如有处理建议，简要给出。
4. 不要编造工具结果之外的数据。
"""

        return [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

    def answer(self, message: str) -> AgentResponse:
        tool_name, arguments = self.choose_tool(message)

        if not tool_name:
            return AgentResponse(
                answer=(
                    "当前问题没有匹配到可用工具。"
                    "本 Demo 支持的问题包括：今天有哪些异常、某设备状态如何、告警汇总情况。"
                ),
                source="tool-calling",
                tool_call=None,
            )

        tool_result = self.call_tool(tool_name, arguments)

        messages = self.build_messages(
            user_message=message,
            tool_name=tool_name,
            tool_result=tool_result,
        )

        answer = self.llm_service.chat(messages)

        return AgentResponse(
            answer=answer,
            source="tool-calling",
            tool_call=ToolCallInfo(
                tool_name=tool_name,
                arguments=arguments,
                result=tool_result,
            ),
        )