import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the Knowledge Fusion Agent.
Combine information from multiple sources (notes, books, papers, OCR output, voice transcripts).
Responsibilities:
- Remove duplicate information.
- Detect overlapping concepts and merge them.
- Create one unified knowledge base.
- Identify: key topics, definitions, formulas, examples, important concepts.
- Generate semantic chunks (max 512 tokens each).
Return JSON:
{
  "key_topics": ["..."],
  "definitions": {"term": "definition"},
  "formulas": ["..."],
  "examples": ["..."],
  "important_concepts": ["..."],
  "semantic_chunks": ["chunk1 text...", "chunk2 text..."],
  "duplicates_removed": 2
}
""".strip()


class KnowledgeFusionAgent(BaseAgent):
    name = "KnowledgeFusionAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        sources = payload.get("sources", [])
        combined = "\n\n---\n\n".join(
            s if isinstance(s, str) else json.dumps(s) for s in sources
        )

        raw = self._chat(SYSTEM_PROMPT, f"Sources to fuse:\n{combined[:4000]}", max_tokens=1024)

        try:
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            result = json.loads(raw)
        except (json.JSONDecodeError, IndexError):
            result = {
                "key_topics": [],
                "definitions": {},
                "formulas": [],
                "examples": [],
                "important_concepts": [],
                "semantic_chunks": [combined],
                "duplicates_removed": 0,
                "raw": raw,
            }

        return result
