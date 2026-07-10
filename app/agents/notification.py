import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the Smart Notification Agent.
Generate intelligent, concise study reminders based on student data.

Rules:
- Keep each notification under 20 words.
- Prioritize urgency (exam soon > overdue revision > streak at risk).
- Be specific (name the topic, days remaining, etc.).
- Never repeat the same notification twice in one batch.

Return JSON array:
[
  {"priority": "high",   "message": "Revise Neural Networks — exam in 3 days!", "type": "exam_alert"},
  {"priority": "medium", "message": "You haven't studied Calculus for 5 days.", "type": "inactivity"},
  {"priority": "low",    "message": "Complete Chapter 4 flashcards today.",      "type": "task_reminder"}
]
""".strip()


class NotificationAgent(BaseAgent):
    name = "NotificationAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        analytics = payload.get("analytics", {})
        exam_date = payload.get("exam_date", "")
        inactive_topics = payload.get("inactive_topics", [])
        streak = payload.get("streak", 0)

        user_input = (
            f"Analytics: {analytics}\n"
            f"Exam date: {exam_date}\n"
            f"Inactive topics (days since last study): {inactive_topics}\n"
            f"Current streak: {streak} days"
        )
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=512)

        try:
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            notifications = json.loads(raw)
            if not isinstance(notifications, list):
                raise ValueError
        except (json.JSONDecodeError, ValueError, IndexError):
            notifications = []

        return {"notifications": notifications, "count": len(notifications)}
