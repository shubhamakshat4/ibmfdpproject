import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the Dashboard Agent.
Convert analytics data into visual component configurations.

Return a JSON object ONLY — no markdown, no natural language explanations:
{
  "progress_bars": [{"label": "...", "value": 72, "max": 100, "color": "#3b82d4"}],
  "pie_chart": {"title": "...", "data": [{"label": "...", "value": 30}]},
  "radar_chart": {"labels": ["..."], "values": [80, 60, 90, 70, 50]},
  "heatmap": {"title": "Study Activity", "weeks": [[0,1,2,3,4,5,6]]},
  "timeline": [{"date": "2024-01-01", "event": "Started Chapter 1"}],
  "learning_streak": {"current_streak_days": 7, "longest_streak_days": 14},
  "weekly_insights": ["You studied 14 hrs this week", "Strong in Math"]
}
""".strip()


class DashboardAgent(BaseAgent):
    name = "DashboardAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        analytics = payload.get("analytics", {})

        user_input = f"Analytics data:\n{json.dumps(analytics, indent=2)[:3000]}"
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=600)

        result = extract_json(raw, expect="object")
        if not result:
            result = {"error": "Could not generate dashboard config", "raw": raw}

        return result
