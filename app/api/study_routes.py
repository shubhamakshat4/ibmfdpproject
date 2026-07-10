from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Any
from app.agents.summarization import SummarizationAgent
from app.agents.flashcard import FlashcardAgent
from app.agents.concept_map import ConceptMapAgent

router = APIRouter(prefix="/study", tags=["Study Material"])

_summary = SummarizationAgent()
_flashcard = FlashcardAgent()
_concept_map = ConceptMapAgent()


class ContentRequest(BaseModel):
    content: str
    topic: str = "General"
    mode: str = "beginner"


class FlashcardRequest(BaseModel):
    content: str
    topic: str = "General"
    max_cards: int = 20


@router.post("/summarize")
def summarize(req: ContentRequest) -> dict[str, Any]:
    try:
        return _summary.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/flashcards")
def flashcards(req: FlashcardRequest) -> dict[str, Any]:
    try:
        return _flashcard.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/concept-map")
def concept_map(req: ContentRequest) -> dict[str, Any]:
    try:
        return _concept_map.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/summarize/stream")
def summarize_stream(req: ContentRequest) -> StreamingResponse:
    """Stream the summarization response token-by-token."""
    def generate():
        try:
            yield from _summary.stream(req.model_dump())
        except Exception as e:
            yield f"\n[ERROR] {e}"
    return StreamingResponse(generate(), media_type="text/plain")
