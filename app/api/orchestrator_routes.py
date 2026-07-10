from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Any
from app.agents.orchestrator import OrchestratorAgent

router = APIRouter(prefix="/orchestrator", tags=["Orchestrator"])
_agent = OrchestratorAgent()


class OrchestratorRequest(BaseModel):
    message: str
    context: str = ""


@router.post("/run")
def run_orchestrator(req: OrchestratorRequest) -> dict[str, Any]:
    try:
        return _agent.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
