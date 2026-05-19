from typing import Protocol


class LLMProvider(Protocol):
    """Chat completion provider."""

    @property
    def name(self) -> str: ...

    @property
    def model(self) -> str: ...

    def chat_messages(self, messages: list[dict[str, str]]) -> tuple[str, str]:
        """Return (answer_text, model_name)."""


class EmbeddingProvider(Protocol):
    """Text embedding provider."""

    @property
    def name(self) -> str: ...

    @property
    def model(self) -> str: ...

    def embed_texts(self, texts: list[str]) -> list[list[float]]: ...

    def embed_texts_batched(self, texts: list[str], batch_size: int) -> list[list[float]]:
        ...
