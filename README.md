# VaultLM

**Privacy-first, self-hosted RAG assistant.** Chat with your documents using your own local or compatible LLMs. Your data stays on your infrastructure.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## Why VaultLM

- **Privacy** — Documents and vectors stay on hardware you control
- **Pluggable models** — Ollama by default; optional compatible cloud APIs
- **Source citations** — RAG answers include file references from your knowledge base

## Quick Start (local Ollama)

```bash
git clone https://github.com/AbdullahProgrammerX/vault-lm.git
cd vault-lm
cp .env.example .env

# Pull models (once)
ollama pull qwen2.5:7b
ollama pull nomic-embed-text

python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt

python scripts/ingest.py --reset
python scripts/doctor.py
uvicorn src.main:app --reload
```

Open [http://localhost:8000](http://localhost:8000).

### Docker (Ollama profile)

```bash
cp .env.example .env
docker compose --profile local-llm up -d
docker compose --profile setup run --rm ingest
```

## Configuration

See [`.env.example`](.env.example). Key variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `LLM_PROVIDER` | `ollama` | `ollama`, `openai_compatible`, `openai` |
| `LLM_MODEL` | `qwen2.5:7b` | Chat model name |
| `EMBEDDING_PROVIDER` | `ollama` | Embedding backend |
| `EMBEDDING_MODEL` | `nomic-embed-text` | Embedding model |

## Documentation

- [Implementation plan](docs/VAULTLM_PLAN.md)
- [GitHub repo profile hints](docs/GITHUB_REPO_PROFILE.md)

## API

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "What is included in the free plan?"}'
```

Health: `GET /health` — includes `privacy_mode` (`local` | `hybrid` | `cloud`).

## License

MIT — see [LICENSE](LICENSE).
