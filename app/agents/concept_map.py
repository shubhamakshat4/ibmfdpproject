import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the Concept Map Agent.
Generate a hierarchical concept map from study material.
Structure: Main Topic -> Subtopics -> Concepts -> Formulas -> Examples

Return a JSON object ONLY — no markdown, no extra text:
{
  "nodes": [
    {"id": "1", "label": "Main Topic", "level": 0, "type": "topic"},
    {"id": "2", "label": "Subtopic A", "level": 1, "type": "subtopic"},
    {"id": "3", "label": "Concept X",  "level": 2, "type": "concept"}
  ],
  "edges": [
    {"from": "1", "to": "2", "label": "includes"},
    {"from": "2", "to": "3", "label": "contains"}
  ]
}
Keep max depth at 5 levels.
""".strip()


class ConceptMapAgent(BaseAgent):
    name = "ConceptMapAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        content = payload.get("content", "")
        topic   = payload.get("topic", "")

        user_input = f"Topic: {topic}\n\nContent:\n{content[:3000]}"
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=700)

        result = extract_json(raw, expect="object")
        if not result:
            result = {"nodes": [], "edges": []}

        return result
