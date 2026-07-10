import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the Quiz Generator Agent.
Generate a comprehensive quiz from study material.
Question types: MCQ, True/False, Fill in the blank, Short Answer, Long Answer.
Difficulty levels: easy, medium, hard.

For each question include:
- type: mcq | true_false | fill_blank | short_answer | long_answer
- question: the question text
- options: ["A)...", "B)...", "C)...", "D)..."] (MCQ only)
- correct_answer: the answer
- explanation: why this is correct
- difficulty: easy | medium | hard
- blooms_level: remember | understand | apply | analyze | evaluate | create

Return a JSON object ONLY — no markdown, no extra text:
{
  "quiz_title": "Topic Quiz",
  "total_questions": N,
  "questions": [...]
}
""".strip()


class QuizGeneratorAgent(BaseAgent):
    name = "QuizGeneratorAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        content    = payload.get("content", "")
        topic      = payload.get("topic", "General")
        difficulty = payload.get("difficulty", self.settings.quiz_default_difficulty)
        counts = {
            "mcq":          payload.get("mcq_count",          self.settings.quiz_mcq_count),
            "true_false":   payload.get("true_false_count",   self.settings.quiz_true_false_count),
            "fill_blank":   payload.get("fill_blank_count",   self.settings.quiz_fill_blank_count),
            "short_answer": payload.get("short_answer_count", self.settings.quiz_short_answer_count),
            "long_answer":  payload.get("long_answer_count",  self.settings.quiz_long_answer_count),
        }

        user_input = (
            f"Topic: {topic}\nDifficulty: {difficulty}\n"
            f"Counts: {counts}\n\nContent:\n{content[:3000]}"
        )
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=1200)

        result = extract_json(raw, expect="object")
        if not result:
            result = {"quiz_title": topic, "total_questions": 0, "questions": []}

        return result
