# VaultLM — Open Source Build Plan

> **Türkçe:** Bu dosya ürünün tam yol haritasıdır. Uygulama adımları aşağıdaki fazlara göre ilerler; ilerleme `CHANGELOG.md` ile takip edilir.

## Product definition

**VaultLM** (`vault-lm`): A privacy-first, self-hosted RAG assistant. Users connect their own LLM and embedding providers via `.env`. Data stays on infrastructure they control.

**One-liner:** Self-hosted, privacy-first RAG assistant — pluggable local or compatible cloud models.

**License:** MIT · **Repo:** [AbdullahProgrammerX/vault-lm](https://github.com/AbdullahProgrammerX/vault-lm)

---

## Strategy: new repo

| New `vault-lm` | Legacy `taskflow-support-bot` |
|----------------|-------------------------------|
| Clean OSS story | TaskFlow demo history mixed in |
| World-standard README from day one | Old phase noise |
| MIT + CONTRIBUTING fresh | Render demo can stay archived |

**Migration:** Code from the learning project → refactor here. Optional archive note on the old repo.

---

## Target architecture

```mermaid
flowchart TB
  subgraph user_env [User environment]
    Docs[Documents MD]
    UI[Web UI]
  end
  subgraph vaultlm [VaultLM server]
    API[FastAPI]
  end
  subgraph providers [Pluggable providers]
    LLM[LLM provider]
    EMB[Embedding provider]
  end
  subgraph storage [Local storage]
    Chroma[(ChromaDB)]
  end
  Docs --> API
  UI --> API
  API --> Chroma
  API --> LLM
  API --> EMB
  LLM -.-> ExternalLLM[Ollama / vLLM / compatible API]
  EMB -.-> ExternalEMB[Embedding runtime]
```

### Privacy levels (documented in `PRIVACY.md`)

| Level | LLM | Embedding | Data location |
|-------|-----|-----------|---------------|
| Maximum | Ollama local | Ollama `nomic-embed-text` | Fully local |
| Hybrid | Local LLM | Cloud embedding API | Mixed — user choice |
| Cloud | Compatible API | Cloud embedding | User-aware opt-in |

---

## Implementation phases

### Phase A — Provider layer (core refactor)

```
src/providers/
  base.py           # LLMProvider, EmbeddingProvider protocols
  registry.py       # get_llm(), get_embedder(), privacy_mode
  ollama.py
  openai_compat.py  # Any OpenAI-compatible base URL
  openai.py         # Optional cloud (technical name only in code)
```

**Config (`.env.example`):**

```env
LLM_PROVIDER=ollama
LLM_BASE_URL=http://localhost:11434
LLM_MODEL=qwen2.5:7b
LLM_API_KEY=

EMBEDDING_PROVIDER=ollama
EMBEDDING_BASE_URL=http://localhost:11434
EMBEDDING_MODEL=nomic-embed-text
EMBEDDING_API_KEY=

CHROMA_COLLECTION=vaultlm_default
```

**Tasks:**

- [x] Plan in repo (`docs/VAULTLM_PLAN.md`)
- [ ] `registry.get_llm().chat_messages(...)`
- [ ] `registry.get_embedder().embed_texts_batched(...)`
- [ ] `/health` → `privacy_mode`, active providers
- [ ] Startup-friendly errors when Ollama is unreachable

### Phase B — Brand and sample data

- [ ] UI: **VaultLM** branding
- [ ] Neutral system prompt (documentation assistant)
- [ ] Demo knowledge base under `data/knowledge_base/demo/`
- [ ] Default collection: `vaultlm_default`

### Phase C — Setup and integration

- [ ] `docker-compose` with `local-llm` profile (Ollama)
- [ ] `scripts/doctor.py` — connectivity checks
- [ ] Quick Start in README (4 commands, local default)

### Phase D — OSS documentation

| File | Purpose |
|------|---------|
| `LICENSE` | MIT |
| `README.md` | Main showcase |
| `PRIVACY.md` | Data flow (product heart) |
| `ARCHITECTURE.md` | Architecture + adding providers |
| `docs/configuration.md` | All env vars |
| `docs/providers/*.md` | Ollama, vLLM, LM Studio, etc. |

### Phase E — Quality

- [ ] Eval suite updated for demo data
- [ ] GitHub Actions (lint + optional eval)
- [ ] Provider-specific eval notes in README

### Phase F — Roadmap (post v1)

| Version | Feature |
|---------|---------|
| v1.0 | Providers, Ollama default, MD ingest, UI, eval, Docker, MIT |
| v1.1 | PDF ingest |
| v1.2 | Embed widget + CORS |
| v1.3 | `sentence-transformers` offline embeddings |
| v2.0 | Multi-workspace, upload UI |
| v2.x | Multimodal (separate epic) |

**Out of v1 scope:** PDF, images, multi-tenant.

---

## Model recommendations (README table)

| Tier | Example | Provider | Hardware |
|------|---------|----------|----------|
| Light | Qwen2.5 3B, Phi-3 mini | Ollama | 8 GB RAM |
| Medium | Qwen2.5 7B, Llama 3.1 8B | Ollama | 16 GB RAM |
| Strong | 70B quant, Mixtral | Ollama / vLLM | GPU 12 GB+ |
| Cloud | Via compatible API | `openai_compatible` | API key |

---

## v1 success criteria

- [ ] Full **local** setup with Ollama (no cloud API key required)
- [ ] `openai_compatible` documented for vLLM / LM Studio
- [ ] README Quick Start completable in ~15 minutes
- [ ] `PRIVACY.md` explains data flow clearly
- [ ] Eval: factual ≥70%, refusal ≥80% (per chosen local model)
- [ ] MIT `LICENSE` at repo root

---

## Risks and mitigations

| Risk | Mitigation |
|------|------------|
| Ollama model not pulled | `doctor.py` + README `ollama pull` |
| Weak model poor RAG | Model matrix + eval disclaimer |
| Embedding/LLM mismatch | Document “use same stack” or both Ollama |

---

## Sprint order

1. **repo-setup** — MIT, migrate code, git remote
2. **providers-core** — abstraction + config
3. **rag-wire** — generator, retriever, indexer
4. **rebrand** — UI, health, demo data
5. **docker-local** — compose + doctor
6. **docs-oss** — README, PRIVACY, ARCHITECTURE
7. **eval-ci** — CI + v1.0.0 release

**Estimate:** 3–4 weeks part-time; 1–2 weeks full-time.

---

*Last updated: 2026-05-19 · Status tracked in repository commits and CHANGELOG.*
