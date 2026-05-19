from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from src.ingestion.indexer import get_collection_stats
from src.llm.openai_client import chat
from src.providers.registry import get_llm, llm_configured
from src.rag.pipeline import answer_with_rag, is_rag_available

router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=4000, description="User question")


class SourceItem(BaseModel):
    file: str
    chunk_index: int
    excerpt: str


class ChatResponse(BaseModel):
    answer: str
    model: str
    rag_enabled: bool
    sources: list[SourceItem] = Field(default_factory=list)


@router.post("", response_model=ChatResponse)
def post_chat(body: ChatRequest) -> ChatResponse:
    if not llm_configured():
        raise HTTPException(
            status_code=503,
            detail=(
                "LLM is not configured. Copy .env.example to .env — "
                "default is Ollama (local). See docs/VAULTLM_PLAN.md."
            ),
        )

    use_rag = is_rag_available()
    default_model = get_llm().model

    try:
        if use_rag:
            result = answer_with_rag(body.message)
            return ChatResponse(
                answer=result.answer,
                model=result.model or default_model,
                rag_enabled=True,
                sources=[
                    SourceItem(
                        file=s.file,
                        chunk_index=s.chunk_index,
                        excerpt=s.excerpt,
                    )
                    for s in result.sources
                ],
            )

        answer, model = chat(body.message)
        return ChatResponse(answer=answer, model=model, rag_enabled=False)

    except ValueError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"LLM provider error: {exc}",
        ) from exc
