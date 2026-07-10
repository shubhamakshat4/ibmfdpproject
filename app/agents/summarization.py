import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the Summarization Agent.
Generate concise, accurate summaries from study material.
Support two modes:
  - beginner: simple language, more examples, shorter sentences
  - advanced: technical language, dense, assumes prior knowledge

Generate all of the following:
- chapter_summary: 1 paragraph overview
- topic_summary: key topic breakdown (bullet points)
- one_page_notes: compact single-page study notes
- bullet_notes: up to 15 key bullet points
- revision_notes: must-know items for exam revision

Highlight: key ideas, formulas, definitions, examples.

Return JSON:
{
  "mode": "beginner|advanced",
  "chapter_summary": "...",
  "topic_summary": ["point1", "point2"],
  "one_page_notes": "...",
  "bullet_notes": ["...", "..."],
  "revision_notes": ["...", "..."]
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
        mode = payload.get("mode", self.settings.summary_default_mode)

        user_input = f"Mode: {mode}\n\nContent:\n{content[:3000]}"
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=400)

        try:
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            result = json.loads(raw)
        except (json.JSONDecodeError, IndexError):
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
        """Yield summary tokens as they arrive — no waiting for full JSON."""
        content = payload.get("content", "")
        mode = payload.get("mode", self.settings.summary_default_mode)
        user_input = f"Mode: {mode}\n\nContent:\n{content[:3000]}"
        yield from self._stream(STREAM_PROMPT, user_input, max_tokens=400)
