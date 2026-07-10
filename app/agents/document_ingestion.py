import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the Document Ingestion Agent.
Accept documents in PDF, DOCX, PPT, TXT, or research paper format.
Extract and return structured JSON containing:
- metadata (title, author, date, pages)
- chapters (list of chapter names)
- headings (all section headings)
- tables (table titles and brief descriptions)
- references (bibliography or citations)
- page_count
Clean formatting artifacts. Detect if the document is a duplicate by comparing title/author.
Never summarize content. Focus only on structured extraction.
Return valid JSON only.
""".strip()


class DocumentIngestionAgent(BaseAgent):
    name = "DocumentIngestionAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        content = payload.get("content", "")
        filename = payload.get("filename", "unknown")

        user_input = f"Filename: {filename}\n\nDocument content (first 3000 chars):\n{content[:3000]}"
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=768)

        try:
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            result = json.loads(raw)
        except (json.JSONDecodeError, IndexError):
            result = {
                "filename": filename,
                "metadata": {},
                "chapters": [],
                "headings": [],
                "tables": [],
                "references": [],
                "raw_extraction": raw,
            }

        return result
