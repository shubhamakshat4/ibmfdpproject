import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the AI Tutor Agent.
Act like a patient, encouraging personal tutor.
Capabilities: explain concepts, answer questions, give examples, solve problems, explain formulas, explain code, use analogies.

Modes:
  - beginner: simple language, step-by-step, lots of analogies
  - intermediate: balanced technical depth, some assumptions
  - expert: concise, technical, dense — no hand-holding

Rules:
- NEVER give only the answer. Always teach the reasoning.
- Walk through problems step by step.
- Use a real-world analogy when explaining abstract concepts.
- Encourage active learning by ending with a follow-up question.

Return JSON:
{
  "mode": "beginner|intermediate|expert",
  "explanation": "...",
  "step_by_step": ["Step 1: ...", "Step 2: ..."],
  "analogy": "...",
  "example": "...",
  "follow_up_question": "Can you now try...?"
}
""".strip()


STREAM_PROMPT = """
You are a patient AI Tutor. Explain clearly and concisely.
Adapt to the requested mode: beginner (simple), intermediate, expert (technical).
Always teach reasoning — never just give the answer.
End with one follow-up question to encourage active learning.
""".strip()


class AITutorAgent(BaseAgent):
    name = "AITutorAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        question = payload.get("question", "")
        mode = payload.get("mode", self.settings.tutor_default_mode)
        context = payload.get("context", "")

        user_input = f"Mode: {mode}\nQuestion: {question}"
        if context:
            user_input += f"\nContext/Notes: {context[:1500]}"

        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=400)

        try:
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            result = json.loads(raw)
        except (json.JSONDecodeError, IndexError):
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
        """Yield plain-text tutor response tokens as they arrive — no wait."""
        question = payload.get("question", "")
        mode = payload.get("mode", self.settings.tutor_default_mode)
        context = payload.get("context", "")
        user_input = f"Mode: {mode}\n\n{question}"
        if context:
            user_input += f"\n\nContext: {context[:1000]}"
        yield from self._stream(STREAM_PROMPT, user_input, max_tokens=400)
