from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Any
from app.agents.quiz_generator import QuizGeneratorAgent
from app.agents.study_planner import StudyPlannerAgent
from app.agents.exam_prediction import ExamPredictionAgent

router = APIRouter(prefix="/assessment", tags=["Quiz, Planner & Exam"])

_quiz = QuizGeneratorAgent()
_planner = StudyPlannerAgent()
_exam = ExamPredictionAgent()


class QuizRequest(BaseModel):
    content: str
    topic: str = "General"
    difficulty: str = "medium"
    mcq_count: int = 10
    true_false_count: int = 5
    fill_blank_count: int = 5
    short_answer_count: int = 3
    long_answer_count: int = 2


class PlannerRequest(BaseModel):
    syllabus: list[str] = []
    exam_date: str = ""
    daily_hours: int = 4
    weak_topics: list[str] = []
    quiz_scores: dict[str, float] = {}


class ExamPredictionRequest(BaseModel):
    syllabus: list[str] = []
    past_papers: str = ""
    performance: dict[str, Any] = {}
    top_n: int = 10


@router.post("/quiz")
def generate_quiz(req: QuizRequest) -> dict[str, Any]:
    try:
        return _quiz.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/study-plan")
def study_plan(req: PlannerRequest) -> dict[str, Any]:
    try:
        return _planner.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/exam-prediction")
def exam_prediction(req: ExamPredictionRequest) -> dict[str, Any]:
    try:
        return _exam.run(req.model_dump())
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
