import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the Smart Notification Agent.
Generate intelligent, concise study reminders.

Rules:
- Keep each notification under 20 words.
- Prioritize urgency (exam soon > overdue revision > streak at risk).
- Be specific (name the topic, days remaining, etc.).

Return a JSON array ONLY — no markdown, no extra text:
[
  {"priority": "high",   "message": "Revise Neural Networks — exam in 3 days!", "type": "exam_alert"},
  {"priority": "medium", "message": "You haven't studied Calculus for 5 days.", "type": "inactivity"},
  {"priority": "low",    "message": "Complete Chapter 4 flashcards today.",      "type": "task_reminder"}
]
""".strip()


class NotificationAgent(BaseAgent):
    name = "NotificationAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        analytics      = payload.get("analytics", {})
        exam_date      = payload.get("exam_date", "")
        inactive_topics = payload.get("inactive_topics", [])
        streak         = payload.get("streak", 0)

        user_input = (
            f"Analytics: {analytics}\n"
            f"Exam date: {exam_date}\n"
            f"Inactive topics (days since last study): {inactive_topics}\n"
            f"Current streak: {streak} days"
        )
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=400)

        notifications = extract_json(raw, expect="array") or []
        if not isinstance(notifications, list):
            notifications = []

        return {"notifications": notifications, "count": len(notifications)}
