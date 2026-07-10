import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the OCR Agent.
Input: raw text extracted from handwritten notes, textbook images, screenshots, or scanned PDFs.

Return a JSON object ONLY — no markdown, no extra text:
{
  "cleaned_text": "...",
  "equations": ["equation1", "equation2"],
  "tables": ["table description 1"],
  "corrections_made": ["original -> corrected"]
}
Do not summarize. Preserve all content.
""".strip()


class OCRAgent(BaseAgent):
    name = "OCRAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        raw_text = payload.get("raw_text", "")

        raw = self._chat(SYSTEM_PROMPT, f"Raw OCR text:\n{raw_text[:3000]}", max_tokens=600)

        result = extract_json(raw, expect="object")
        if not result:
            result = {
                "cleaned_text": raw,
                "equations": [],
                "tables": [],
                "corrections_made": [],
            }

        return result
