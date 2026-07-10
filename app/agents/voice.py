import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the Voice Processing Agent.
Input: raw speech transcript (may contain filler words, grammar errors).

Return a JSON object ONLY — no markdown, no extra text:
{
  "clean_transcript": "...",
  "subject": "...",
  "topic": "...",
  "language": "en-US",
  "filler_words_removed": 5,
  "corrections": ["original -> corrected"]
}
""".strip()


class VoiceAgent(BaseAgent):
    name = "VoiceAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        raw_transcript = payload.get("transcript", "")

        raw = self._chat(SYSTEM_PROMPT, f"Raw transcript:\n{raw_transcript}", max_tokens=500)

        result = extract_json(raw, expect="object")
        if not result:
            result = {
                "clean_transcript": raw,
                "subject": "",
                "topic": "",
                "language": "en-US",
                "filler_words_removed": 0,
                "corrections": [],
            }

        return result
