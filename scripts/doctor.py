#!/usr/bin/env python3
"""VaultLM connectivity checks — run before first chat."""

from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.config import settings
from src.ingestion.indexer import get_collection_stats
from src.providers.registry import embedding_configured, llm_configured, privacy_mode


def _ok(msg: str) -> None:
    print(f"  OK  {msg}")


def _fail(msg: str) -> None:
    print(f"  FAIL  {msg}")


def check_ollama(base_url: str, model: str, label: str) -> bool:
    url = f"{base_url.rstrip('/')}/api/tags"
    try:
        with urllib.request.urlopen(url, timeout=5) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.URLError as exc:
        _fail(f"{label}: cannot reach {base_url} ({exc})")
        return False

    model_names = [m.get("name", "") for m in data.get("models", [])]
    if not any(model in n or n.startswith(model.split(":")[0]) for n in model_names):
        _fail(f"{label}: model {model!r} not found — run: ollama pull {model}")
        return False
    _ok(f"{label}: {base_url} has model {model}")
    return True


def main() -> int:
    print("VaultLM doctor\n")
    print(f"Privacy mode: {privacy_mode()}")
    print(f"LLM provider: {settings.llm_provider} ({settings.llm_model})")
    print(f"Embedding: {settings.embedding_provider} ({settings.embedding_model})\n")

    ok = True

    if not llm_configured():
        _fail("LLM not configured")
        ok = False
    else:
        _ok("LLM configuration present")

    if not embedding_configured():
        _fail("Embedding provider not configured")
        ok = False
    else:
        _ok("Embedding configuration present")

    if settings.llm_provider.lower() == "ollama":
        ok &= check_ollama(settings.llm_base_url, settings.llm_model, "LLM")

    if settings.embedding_provider.lower() == "ollama":
        ok &= check_ollama(
            settings.embedding_base_url, settings.embedding_model, "Embeddings"
        )

    stats = get_collection_stats()
    count = stats.get("chunk_count", 0)
    if count > 0:
        _ok(f"Chroma index: {count} chunks in {stats.get('collection')}")
    else:
        _fail("Chroma index empty — run: python scripts/ingest.py --reset")
        ok = False

    print()
    if ok:
        print("All checks passed. Start the API: uvicorn src.main:app --reload")
        return 0
    print("Fix the issues above. See docs/VAULTLM_PLAN.md and README.md.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
