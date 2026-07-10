from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import Any
from app.agents.document_ingestion import DocumentIngestionAgent
from app.agents.ocr import OCRAgent
from app.agents.voice import VoiceAgent

router = APIRouter(prefix="/ingest", tags=["Ingestion & OCR & Voice"])

_doc_agent = DocumentIngestionAgent()
_ocr_agent = OCRAgent()
_voice_agent = VoiceAgent()


class TextPayload(BaseModel):
    content: str
    filename: str = "document.txt"


class OCRPayload(BaseModel):
    raw_text: str


class VoicePayload(BaseModel):
    transcript: str


@router.post("/document")
def ingest_document(req: TextPayload) -> dict[str, Any]:
    try:
        return _doc_agent.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/ocr")
def run_ocr(req: OCRPayload) -> dict[str, Any]:
    try:
        return _ocr_agent.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/voice")
def process_voice(req: VoicePayload) -> dict[str, Any]:
    try:
        return _voice_agent.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
