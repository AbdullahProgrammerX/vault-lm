from openai import OpenAI

from src.config import settings


class OpenAILLMProvider:
    """Official cloud API (OpenAI-compatible SDK, default endpoint)."""

    def __init__(
        self,
        api_key: str | None = None,
        model: str | None = None,
        base_url: str | None = None,
    ) -> None:
        key = (api_key or settings.llm_api_key or settings.openai_api_key).strip()
        if not key:
            raise ValueError(
                "LLM API key is not set. Set LLM_API_KEY or OPENAI_API_KEY in .env."
            )
        self._client = OpenAI(api_key=key, base_url=base_url or None)
        self._model = model or settings.llm_model or settings.openai_chat_model

    @property
    def name(self) -> str:
        return "openai"

    @property
    def model(self) -> str:
        return self._model

    def chat_messages(self, messages: list[dict[str, str]]) -> tuple[str, str]:
        response = self._client.chat.completions.create(
            model=self._model,
            messages=messages,
        )
        answer = response.choices[0].message.content or ""
        return answer, self._model


class OpenAIEmbeddingProvider:
    def __init__(
        self,
        api_key: str | None = None,
        model: str | None = None,
        base_url: str | None = None,
    ) -> None:
        key = (api_key or settings.embedding_api_key or settings.openai_api_key).strip()
        if not key:
            raise ValueError(
                "Embedding API key is not set. Set EMBEDDING_API_KEY or OPENAI_API_KEY."
            )
        self._client = OpenAI(api_key=key, base_url=base_url or None)
        self._model = model or settings.embedding_model or settings.openai_embedding_model

    @property
    def name(self) -> str:
        return "openai"

    @property
    def model(self) -> str:
        return self._model

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        response = self._client.embeddings.create(model=self._model, input=texts)
        return [item.embedding for item in response.data]

    def embed_texts_batched(self, texts: list[str], batch_size: int) -> list[list[float]]:
        all_vectors: list[list[float]] = []
        for start in range(0, len(texts), batch_size):
            batch = texts[start : start + batch_size]
            all_vectors.extend(self.embed_texts(batch))
        return all_vectors
