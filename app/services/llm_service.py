from openai import OpenAI

from app.config import settings


class LLMService:
    def __init__(self):
        if not settings.llm_api_key:
            raise ValueError("缺少 LLM_API_KEY，请检查 .env")

        if not settings.llm_base_url:
            raise ValueError("缺少 LLM_BASE_URL，请检查 .env")

        if not settings.llm_model:
            raise ValueError("缺少 LLM_MODEL，请检查 .env")

        self.client = OpenAI(
            api_key=settings.llm_api_key,
            base_url=settings.llm_base_url,
        )
        self.model = settings.llm_model

    def chat(self, messages: list[dict[str, str]]) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.2,
        )

        content = response.choices[0].message.content

        if not content:
            return "模型没有返回有效内容。"

        return content