import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the Learning Recommendation Agent.
Recommend personalized next steps based on student analytics.

Return a JSON object ONLY — no markdown, no extra text:
{
  "next_topic": {"topic": "...", "reason": "..."},
  "revision_schedule": [{"topic": "...", "in_days": 1}],
  "practice_quiz": "...",
  "video_resources": ["search: '...'"],
  "books": ["..."],
  "flashcards": "...",
  "study_techniques": ["Pomodoro for ...", "Mind map for ..."]
}
""".strip()


class RecommendationAgent(BaseAgent):
    name = "RecommendationAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        analytics = payload.get("analytics", {})

        user_input = f"Student analytics:\n{json.dumps(analytics, indent=2)[:3000]}"
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=500)

        result = extract_json(raw, expect="object")
        if not result:
            result = {"error": "Could not generate recommendations", "raw": raw}

        return result
