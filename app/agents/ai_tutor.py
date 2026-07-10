import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are a patient AI Tutor. Explain clearly and concisely.
Adapt to the requested mode: beginner (simple, analogies), intermediate, expert (technical).
Always teach reasoning — never just give the answer.

Return a JSON object ONLY — no markdown, no extra text:
{
  "mode": "beginner",
  "explanation": "...",
  "step_by_step": ["Step 1: ...", "Step 2: ..."],
  "analogy": "...",
  "example": "...",
  "follow_up_question": "Can you now try...?"
}
""".strip()

STREAM_PROMPT = """
You are a patient AI Tutor. Explain clearly and concisely.
Adapt to the mode: beginner (simple), intermediate, expert (technical).
Always teach reasoning. End with one follow-up question to encourage active learning.
""".strip()


class AITutorAgent(BaseAgent):
    name = "AITutorAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        question = payload.get("question", "")
        mode     = payload.get("mode", self.settings.tutor_default_mode)
        context  = payload.get("context", "")

        user_input = f"Mode: {mode}\nQuestion: {question}"
        if context:
            user_input += f"\nContext: {context[:1500]}"

        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=500)

        result = extract_json(raw, expect="object")
        if not result:
            result = {
                "mode": mode,
                "explanation": raw,
                "step_by_step": [],
                "analogy": "",
                "example": "",
                "follow_up_question": "",
            }

        return result

    def stream(self, payload: dict[str, Any]):
        question = payload.get("question", "")
        mode     = payload.get("mode", self.settings.tutor_default_mode)
        context  = payload.get("context", "")
        user_input = f"Mode: {mode}\n\n{question}"
        if context:
            user_input += f"\n\nContext: {context[:1000]}"
        yield from self._stream(STREAM_PROMPT, user_input, max_tokens=500)
