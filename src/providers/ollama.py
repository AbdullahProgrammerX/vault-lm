import json
import urllib.error
import urllib.request

from src.config import settings


class OllamaLLMProvider:
    def __init__(
        self,
        base_url: str | None = None,
        model: str | None = None,
    ) -> None:
        self._base_url = (base_url or settings.llm_base_url).rstrip("/")
        self._model = model or settings.llm_model

    @property
    def name(self) -> str:
        return "ollama"

    @property
    def model(self) -> str:
        return self._model

    def chat_messages(self, messages: list[dict[str, str]]) -> tuple[str, str]:
        url = f"{self._base_url}/api/chat"
        payload = json.dumps(
            {"model": self._model, "messages": messages, "stream": False}
        ).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.URLError as exc:
            raise ValueError(
                f"Cannot reach Ollama at {self._base_url}. "
                f"Start Ollama and run: ollama pull {self._model}. "
                f"Details: {exc}"
            ) from exc

        message = data.get("message") or {}
        answer = message.get("content") or ""
        return answer, self._model


class OllamaEmbeddingProvider:
    def __init__(
        self,
        base_url: str | None = None,
        model: str | None = None,
    ) -> None:
        self._base_url = (base_url or settings.embedding_base_url).rstrip("/")
        self._model = model or settings.embedding_model

    @property
    def name(self) -> str:
        return "ollama"

    @property
    def model(self) -> str:
        return self._model

    def embed_texts(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        url = f"{self._base_url}/api/embed"
        payload = json.dumps({"model": self._model, "input": texts}).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.URLError as exc:
            raise ValueError(
                f"Cannot reach Ollama embeddings at {self._base_url}. "
                f"Run: ollama pull {self._model}. Details: {exc}"
            ) from exc

        embeddings = data.get("embeddings")
        if embeddings is None:
            # Older single-vector shape
            single = data.get("embedding")
            if single is not None:
                return [single]
            raise ValueError(f"Unexpected Ollama embed response: {data}")
        return embeddings

    def embed_texts_batched(self, texts: list[str], batch_size: int) -> list[list[float]]:
        all_vectors: list[list[float]] = []
        for start in range(0, len(texts), batch_size):
            batch = texts[start : start + batch_size]
            all_vectors.extend(self.embed_texts(batch))
        return all_vectors
