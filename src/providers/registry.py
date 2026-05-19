from functools import lru_cache

from src.config import settings
from src.providers.base import EmbeddingProvider, LLMProvider
from src.providers.ollama import OllamaEmbeddingProvider, OllamaLLMProvider
from src.providers.openai_compat import (
    OpenAICompatibleEmbeddingProvider,
    OpenAICompatibleLLMProvider,
)
from src.providers.openai_provider import OpenAIEmbeddingProvider, OpenAILLMProvider

LOCAL_PROVIDERS = frozenset({"ollama"})


def _build_llm() -> LLMProvider:
    provider = settings.llm_provider.lower()
    if provider == "ollama":
        return OllamaLLMProvider()
    if provider == "openai_compatible":
        return OpenAICompatibleLLMProvider(
            api_key=settings.llm_api_key,
            model=settings.llm_model,
            base_url=settings.llm_base_url,
        )
    if provider == "openai":
        return OpenAILLMProvider(
            api_key=settings.llm_api_key,
            model=settings.llm_model,
        )
    raise ValueError(
        f"Unknown LLM_PROVIDER={settings.llm_provider!r}. "
        "Use ollama, openai_compatible, or openai."
    )


def _build_embedder() -> EmbeddingProvider:
    provider = settings.embedding_provider.lower()
    if provider == "ollama":
        return OllamaEmbeddingProvider()
    if provider == "openai_compatible":
        return OpenAICompatibleEmbeddingProvider(
            api_key=settings.embedding_api_key,
            model=settings.embedding_model,
            base_url=settings.embedding_base_url,
        )
    if provider == "openai":
        return OpenAIEmbeddingProvider(
            api_key=settings.embedding_api_key,
            model=settings.embedding_model,
        )
    raise ValueError(
        f"Unknown EMBEDDING_PROVIDER={settings.embedding_provider!r}. "
        "Use ollama, openai_compatible, or openai."
    )


@lru_cache(maxsize=1)
def get_llm() -> LLMProvider:
    return _build_llm()


@lru_cache(maxsize=1)
def get_embedder() -> EmbeddingProvider:
    return _build_embedder()


def clear_provider_cache() -> None:
    get_llm.cache_clear()
    get_embedder.cache_clear()


def llm_configured() -> bool:
    """Whether chat can run without configuration errors."""
    provider = settings.llm_provider.lower()
    if provider == "ollama":
        return True
    if provider in ("openai", "openai_compatible"):
        return bool(
            settings.llm_api_key.strip() or settings.openai_api_key.strip()
        )
    return False


def embedding_configured() -> bool:
    provider = settings.embedding_provider.lower()
    if provider == "ollama":
        return True
    if provider in ("openai", "openai_compatible"):
        return bool(
            settings.embedding_api_key.strip() or settings.openai_api_key.strip()
        )
    return False


def privacy_mode() -> str:
    """
    local — both providers are local (Ollama).
    hybrid — one local, one remote.
    cloud — both use remote API providers.
    """
    llm_local = settings.llm_provider.lower() in LOCAL_PROVIDERS
    emb_local = settings.embedding_provider.lower() in LOCAL_PROVIDERS
    if llm_local and emb_local:
        return "local"
    if llm_local or emb_local:
        return "hybrid"
    return "cloud"
