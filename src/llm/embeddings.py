from src.config import settings
from src.providers.registry import get_embedder


def embed_texts(texts: list[str]) -> list[list[float]]:
    return get_embedder().embed_texts(texts)


def embed_texts_batched(texts: list[str]) -> list[list[float]]:
    return get_embedder().embed_texts_batched(texts, settings.embedding_batch_size)
