import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    app_name: str = os.getenv("APP_NAME", "Python RAG Demo")
    app_env: str = os.getenv("APP_ENV", "dev")

    # Day 4 用：聊天模型
    llm_api_key: str | None = os.getenv("LLM_API_KEY")
    llm_base_url: str = os.getenv("LLM_BASE_URL", "")
    llm_model: str = os.getenv("LLM_MODEL", "")

    # Day 3 用：Embedding 模型
    embedding_api_key: str | None = os.getenv("EMBEDDING_API_KEY")
    embedding_base_url: str = os.getenv("EMBEDDING_BASE_URL", "")
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "text-embedding-v4")

    # Day 3 用：Chroma
    chroma_path: str = os.getenv("CHROMA_PATH", "storage/chroma")
    chroma_collection: str = os.getenv("CHROMA_COLLECTION", "street_lamp_docs")


settings = Settings()