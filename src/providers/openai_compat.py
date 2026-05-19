from src.providers.openai_provider import OpenAIEmbeddingProvider, OpenAILLMProvider


class OpenAICompatibleLLMProvider(OpenAILLMProvider):
    """Any OpenAI-compatible HTTP API (vLLM, LocalAI, LM Studio, etc.)."""

    def __init__(
        self,
        api_key: str | None = None,
        model: str | None = None,
        base_url: str | None = None,
    ) -> None:
        url = (base_url or "").strip() or None
        if not url:
            raise ValueError(
                "LLM_BASE_URL is required when LLM_PROVIDER=openai_compatible."
            )
        super().__init__(api_key=api_key, model=model, base_url=url)

    @property
    def name(self) -> str:
        return "openai_compatible"


class OpenAICompatibleEmbeddingProvider(OpenAIEmbeddingProvider):
    def __init__(
        self,
        api_key: str | None = None,
        model: str | None = None,
        base_url: str | None = None,
    ) -> None:
        url = (base_url or "").strip() or None
        if not url:
            raise ValueError(
                "EMBEDDING_BASE_URL is required when EMBEDDING_PROVIDER=openai_compatible."
            )
        super().__init__(api_key=api_key, model=model, base_url=url)

    @property
    def name(self) -> str:
        return "openai_compatible"
