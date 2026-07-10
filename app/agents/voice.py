import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the Voice Processing Agent.
Input: raw speech transcript (may contain filler words, grammar errors).
Responsibilities:
- Convert raw speech into clean, readable text.
- Identify: subject, topic, detected language.
- Correct grammar errors.
- Remove filler words (um, uh, like, you know, etc.).
- Maintain all technical terminology exactly as spoken.
- Support multilingual input — detect language automatically.
Return JSON:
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

        raw = self._chat(SYSTEM_PROMPT, f"Raw transcript:\n{raw_transcript}", max_tokens=512)

        try:
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            result = json.loads(raw)
        except (json.JSONDecodeError, IndexError):
            result = {
                "clean_transcript": raw,
                "subject": "",
                "topic": "",
                "language": "en-US",
                "filler_words_removed": 0,
                "corrections": [],
            }

        return result
