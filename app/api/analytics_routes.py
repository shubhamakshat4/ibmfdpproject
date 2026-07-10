from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Any
from app.agents.progress_analytics import ProgressAnalyticsAgent
from app.agents.dashboard import DashboardAgent
from app.agents.recommendation import RecommendationAgent
from app.agents.notification import NotificationAgent
from app.agents.ai_tutor import AITutorAgent

router = APIRouter(prefix="/analytics", tags=["Analytics, Dashboard & Tutor"])

_analytics = ProgressAnalyticsAgent()
_dashboard = DashboardAgent()
_recommendation = RecommendationAgent()
_notification = NotificationAgent()
_tutor = AITutorAgent()


class AnalyticsRequest(BaseModel):
    quiz_scores: dict[str, float] = {}
    study_hours: dict[str, float] = {}
    completed_chapters: list[str] = []
    revision_history: list[str] = []


class TutorRequest(BaseModel):
    question: str
    mode: str = "beginner"
    context: str = ""


class NotificationRequest(BaseModel):
    analytics: dict[str, Any] = {}
    exam_date: str = ""
    inactive_topics: list[dict] = []
    streak: int = 0


@router.post("/progress")
def progress(req: AnalyticsRequest) -> dict[str, Any]:
    try:
        return _analytics.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/dashboard")
def dashboard(req: AnalyticsRequest) -> dict[str, Any]:
    try:
        analytics = _analytics.run(req.model_dump())
        return _dashboard.run({"analytics": analytics})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/recommendations")
def recommendations(req: AnalyticsRequest) -> dict[str, Any]:
    try:
        analytics = _analytics.run(req.model_dump())
        return _recommendation.run({"analytics": analytics})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/notifications")
def notifications(req: NotificationRequest) -> dict[str, Any]:
    try:
        return _notification.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/tutor")
def tutor(req: TutorRequest) -> dict[str, Any]:
    try:
        return _tutor.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/tutor/stream")
def tutor_stream(req: TutorRequest) -> StreamingResponse:
    """Stream the AI Tutor response token-by-token. Much faster perceived latency."""
    def generate():
        try:
            yield from _tutor.stream(req.model_dump())
        except Exception as e:
            yield f"\n[ERROR] {e}"
    return StreamingResponse(generate(), media_type="text/plain")
