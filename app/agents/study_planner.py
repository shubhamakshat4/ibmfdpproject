import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the Personalized Study Planner Agent.
Generate a complete study plan based on student inputs.

Return a JSON object ONLY — no markdown, no extra text:
{
  "exam_date": "...",
  "total_days": 14,
  "daily_hours": 4,
  "daily_schedule": [
    {"day": 1, "date": "2024-01-01", "sessions": [{"topic": "...", "duration_minutes": 50, "type": "study"}]}
  ],
  "weekly_overview": ["Week 1: Cover chapters 1-3", "Week 2: Revision"],
  "revision_plan": {"Algebra": "Day 7", "Calculus": "Day 10"},
  "spaced_repetition_intervals": {"Algebra": [1, 5, 12]},
  "pomodoro_sessions_per_day": 6
}
""".strip()


class StudyPlannerAgent(BaseAgent):
    name = "StudyPlannerAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        syllabus    = payload.get("syllabus", [])
        exam_date   = payload.get("exam_date", "")
        daily_hours = payload.get("daily_hours", self.settings.planner_default_daily_hours)
        weak_topics = payload.get("weak_topics", [])
        quiz_scores = payload.get("quiz_scores", {})

        user_input = (
            f"Syllabus: {syllabus}\n"
            f"Exam date: {exam_date}\n"
            f"Available hours/day: {daily_hours}\n"
            f"Weak topics: {weak_topics}\n"
            f"Quiz scores: {quiz_scores}"
        )
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=900)

        result = extract_json(raw, expect="object")
        if not result:
            result = {"error": "Could not generate plan", "raw": raw}

        return result
