from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Any
from app.agents.knowledge_fusion import KnowledgeFusionAgent
from app.agents.rag_retrieval import RAGRetrievalAgent

router = APIRouter(prefix="/knowledge", tags=["Knowledge & RAG"])

_fusion = KnowledgeFusionAgent()
_rag = RAGRetrievalAgent()


class FusionRequest(BaseModel):
    sources: list[str]


class RAGRequest(BaseModel):
    query: str
    chunks: list[str] = []
    top_k: int = 5


@router.post("/fuse")
def fuse_knowledge(req: FusionRequest) -> dict[str, Any]:
    try:
        return _fusion.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/retrieve")
def retrieve(req: RAGRequest) -> dict[str, Any]:
    try:
        return _rag.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
