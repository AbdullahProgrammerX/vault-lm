from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    # LLM provider
    llm_provider: str = "ollama"
    llm_base_url: str = "http://localhost:11434"
    llm_model: str = "qwen2.5:7b"
    llm_api_key: str = ""

    # Embedding provider (can differ from LLM)
    embedding_provider: str = "ollama"
    embedding_base_url: str = "http://localhost:11434"
    embedding_model: str = "nomic-embed-text"
    embedding_api_key: str = ""

    # Legacy OpenAI env names (backward compatible)
    openai_api_key: str = ""
    openai_chat_model: str = "gpt-4o-mini"
    openai_embedding_model: str = "text-embedding-3-small"

    knowledge_base_dir: Path = PROJECT_ROOT / "data" / "knowledge_base"
    chroma_persist_dir: Path = PROJECT_ROOT / "chroma_data"
    chroma_collection_name: str = "vaultlm_default"

    chunk_size: int = 800
    chunk_overlap: int = 100
    embedding_batch_size: int = 64
    rag_top_k: int = 4

    admin_api_key: str = ""
    rate_limit_requests: int = 30
    rate_limit_window_seconds: int = 60

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def api_key_configured(self) -> bool:
        """Legacy alias — True when a cloud API key is present."""
        return bool(self.openai_api_key.strip() or self.llm_api_key.strip())

    @property
    def admin_api_key_configured(self) -> bool:
        return bool(self.admin_api_key.strip())


settings = Settings()
