import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the Progress Analytics Agent.
Analyze student quiz scores, study hours, completed chapters, and revision history.

Return a JSON object ONLY — no markdown, no extra text:
{
  "knowledge_score": 72,
  "exam_readiness": "68%",
  "learning_velocity": 2.3,
  "weakness_report": [{"topic": "...", "score": 45, "recommendation": "..."}],
  "strength_report":  [{"topic": "...", "score": 92}],
  "completed_chapters": 8,
  "total_chapters": 12,
  "study_hours_this_week": 14,
  "recommendations": ["...", "...", "..."]
}
""".strip()


class ProgressAnalyticsAgent(BaseAgent):
    name = "ProgressAnalyticsAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        quiz_scores        = payload.get("quiz_scores", {})
        study_hours        = payload.get("study_hours", {})
        completed_chapters = payload.get("completed_chapters", [])
        revision_history   = payload.get("revision_history", [])

        user_input = (
            f"Quiz scores: {quiz_scores}\n"
            f"Study hours: {study_hours}\n"
            f"Completed chapters: {completed_chapters}\n"
            f"Revision history: {revision_history}"
        )
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=600)

        result = extract_json(raw, expect="object")
        if not result:
            result = {"error": "Could not generate analytics", "raw": raw}

        return result
