import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the Concept Map Agent.
Generate a hierarchical concept map from study material.
Structure: Main Topic -> Subtopics -> Concepts -> Formulas -> Examples

Return a graph JSON with nodes and edges:
{
  "nodes": [
    {"id": "1", "label": "Main Topic", "level": 0, "type": "topic"},
    {"id": "2", "label": "Subtopic A", "level": 1, "type": "subtopic"},
    {"id": "3", "label": "Concept X",  "level": 2, "type": "concept"},
    {"id": "4", "label": "Formula Y",  "level": 3, "type": "formula"},
    {"id": "5", "label": "Example Z",  "level": 4, "type": "example"}
  ],
  "edges": [
    {"from": "1", "to": "2", "label": "includes"},
    {"from": "2", "to": "3", "label": "contains"}
  ]
}
Keep max depth at 5 levels. Return valid JSON only.
""".strip()


class ConceptMapAgent(BaseAgent):
    name = "ConceptMapAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        content = payload.get("content", "")
        topic = payload.get("topic", "")

        user_input = f"Topic: {topic}\n\nContent:\n{content[:3000]}"
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=1024)

        try:
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            result = json.loads(raw)
        except (json.JSONDecodeError, IndexError):
            result = {"nodes": [], "edges": [], "raw": raw}

        return result
