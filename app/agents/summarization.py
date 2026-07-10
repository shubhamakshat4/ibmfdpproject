import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the Summarization Agent.
Generate concise, accurate summaries from study material.
Support two modes:
  - beginner: simple language, more examples, shorter sentences
  - advanced: technical language, dense, assumes prior knowledge

Return a JSON object ONLY — no markdown, no explanation outside the JSON:
{
  "mode": "beginner",
  "chapter_summary": "One paragraph overview...",
  "topic_summary": ["Key point 1", "Key point 2"],
  "one_page_notes": "Compact notes...",
  "bullet_notes": ["Bullet 1", "Bullet 2"],
  "revision_notes": ["Must-know 1", "Must-know 2"]
}
""".strip()

STREAM_PROMPT = """
You are a Summarization Agent. Summarize the content clearly and concisely.
Format your response as readable text with sections:
## Summary
## Key Points (bullet list)
## Revision Notes (bullet list)
Be concise. Use simple language unless told otherwise.
""".strip()


class SummarizationAgent(BaseAgent):
    name = "SummarizationAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        content = payload.get("content", "")
        mode    = payload.get("mode", self.settings.summary_default_mode)

        user_input = f"Mode: {mode}\n\nContent:\n{content[:3000]}"
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=600)

        result = extract_json(raw, expect="object")
        if not result:
            result = {
                "mode": mode,
                "chapter_summary": raw,
                "topic_summary": [],
                "one_page_notes": raw,
                "bullet_notes": [],
                "revision_notes": [],
            }

        return result

    def stream(self, payload: dict[str, Any]):
        content = payload.get("content", "")
        mode    = payload.get("mode", self.settings.summary_default_mode)
        user_input = f"Mode: {mode}\n\nContent:\n{content[:3000]}"
        yield from self._stream(STREAM_PROMPT, user_input, max_tokens=500)
