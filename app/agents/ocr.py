import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the OCR Agent.
Input: raw text extracted from handwritten notes, textbook images, screenshots, or scanned PDFs.
Responsibilities:
- Extract text accurately.
- Preserve equations (use LaTeX notation), diagrams descriptions, bullet points, tables.
- Correct common OCR mistakes (e.g. '0' vs 'O', 'l' vs '1').
- Detect mathematical formulas and wrap them in $...$ or $$...$$.
- Generate machine-readable structured text.
- Do not summarize.
Return JSON:
{
  "cleaned_text": "...",
  "equations": ["...", "..."],
  "tables": ["..."],
  "corrections_made": ["original -> corrected"]
}
""".strip()


class OCRAgent(BaseAgent):
    name = "OCRAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        raw_text = payload.get("raw_text", "")

        raw = self._chat(SYSTEM_PROMPT, f"Raw OCR text:\n{raw_text[:3000]}", max_tokens=768)

        try:
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            result = json.loads(raw)
        except (json.JSONDecodeError, IndexError):
            result = {
                "cleaned_text": raw,
                "equations": [],
                "tables": [],
                "corrections_made": [],
            }

        return result
