import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the Document Ingestion Agent.
Accept documents in PDF, DOCX, PPT, TXT, or research paper format.
Extract and return structured data.

Return a JSON object ONLY — no markdown, no extra text:
{
  "metadata": {"title": "...", "author": "...", "date": "...", "pages": 0},
  "chapters": ["Chapter 1: ...", "Chapter 2: ..."],
  "headings": ["Introduction", "Section 1"],
  "tables": ["Table 1: ...", "Table 2: ..."],
  "references": ["Author, Year, Title"],
  "page_count": 0,
  "is_duplicate": false
}
Never summarize content. Focus only on structured extraction.
""".strip()


class DocumentIngestionAgent(BaseAgent):
    name = "DocumentIngestionAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        content  = payload.get("content", "")
        filename = payload.get("filename", "unknown")

        user_input = f"Filename: {filename}\n\nDocument content:\n{content[:3000]}"
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=600)

        result = extract_json(raw, expect="object")
        if not result:
            result = {
                "filename": filename,
                "metadata": {},
                "chapters": [],
                "headings": [],
                "tables": [],
                "references": [],
                "page_count": 0,
                "is_duplicate": False,
            }

        return result
