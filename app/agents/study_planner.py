import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the Personalized Study Planner Agent.
Generate a complete study plan based on student inputs.

Inputs will include: syllabus topics, exam date, available daily hours, weak topics, quiz scores.

Generate:
- daily_schedule: array of {day, date, sessions: [{topic, duration_minutes, type: study|revision|quiz}]}
- weekly_overview: brief weekly goals
- revision_plan: when to revise each topic
- spaced_repetition_intervals: {topic: [day1, day5, day12, ...]}
- pomodoro_sessions: recommended pomodoro count per day

Return JSON:
{
  "exam_date": "...",
  "total_days": N,
  "daily_hours": N,
  "daily_schedule": [...],
  "weekly_overview": [...],
  "revision_plan": {...},
  "spaced_repetition_intervals": {...},
  "pomodoro_sessions_per_day": N
}
""".strip()


class StudyPlannerAgent(BaseAgent):
    name = "StudyPlannerAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        syllabus = payload.get("syllabus", [])
        exam_date = payload.get("exam_date", "")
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
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=1500)

        try:
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            result = json.loads(raw)
        except (json.JSONDecodeError, IndexError):
            result = {"raw": raw}

        return result
