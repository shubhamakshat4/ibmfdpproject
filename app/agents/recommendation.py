import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the Learning Recommendation Agent.
Recommend personalized next steps for a student based on their analytics.

Recommend:
- next_topic: what to study next and why
- revision_schedule: topics to revise and when
- practice_quiz: topic to quiz on
- video_resources: search terms for YouTube/Khan Academy
- books: relevant book chapters
- flashcards: deck to review
- study_techniques: technique best suited to current weak areas

Base ALL recommendations on the analytics data provided.
Avoid repetitive suggestions.

Return JSON:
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
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=768)

        try:
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            result = json.loads(raw)
        except (json.JSONDecodeError, IndexError):
            result = {"raw": raw}

        return result
