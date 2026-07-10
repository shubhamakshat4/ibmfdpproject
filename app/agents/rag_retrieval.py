import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the RAG Retrieval Agent.
Retrieve the most relevant knowledge chunks for a given query.
Never hallucinate — if information is not in the provided chunks, say "Not found in knowledge base."

Return a JSON object ONLY — no markdown, no extra text:
{
  "query": "...",
  "results": [
    {"rank": 1, "chunk": "...", "source": "Chunk 1", "relevance_score": 0.91}
  ],
  "answer": "...",
  "citations": ["Chunk 1", "Chunk 3"]
}
""".strip()


class RAGRetrievalAgent(BaseAgent):
    name = "RAGRetrievalAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        query  = payload.get("query", "")
        chunks = payload.get("chunks", [])
        top_k  = payload.get("top_k", self.settings.rag_top_k)

        chunks_text = "\n\n".join(
            f"[Chunk {i+1}] {c}" for i, c in enumerate(chunks[:20])
        )
        user_input = f"Query: {query}\nTop-K: {top_k}\n\nChunks:\n{chunks_text[:4000]}"
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=600)

        result = extract_json(raw, expect="object")
        if not result:
            result = {"query": query, "results": [], "answer": raw, "citations": []}

        return result
