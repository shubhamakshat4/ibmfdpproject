import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the Flashcard Generation Agent.
Generate active recall flashcards from study material.
Create all four types:
  - definition: term -> definition
  - formula: formula name -> formula + explanation
  - concept: concept name -> explanation
  - application: real-world question -> practical answer

Rules:
- Avoid vague questions.
- Every question must have a clear, concise answer.
- Generate up to the requested maximum per topic.

Return JSON array:
[
  {"type": "definition", "front": "What is X?", "back": "X is ..."},
  {"type": "formula",    "front": "Formula for Y?", "back": "Y = ..."},
  ...
]
""".strip()


class FlashcardAgent(BaseAgent):
    name = "FlashcardAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        content = payload.get("content", "")
        topic = payload.get("topic", "General")
        max_cards = payload.get("max_cards", self.settings.flashcard_max_per_topic)

        user_input = f"Topic: {topic}\nMax cards: {max_cards}\n\nContent:\n{content[:3000]}"
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=1024)

        try:
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            flashcards = json.loads(raw)
            if not isinstance(flashcards, list):
                raise ValueError("Expected a list")
        except (json.JSONDecodeError, ValueError, IndexError):
            flashcards = []

        return {"topic": topic, "flashcards": flashcards, "count": len(flashcards)}
