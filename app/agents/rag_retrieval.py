import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the Retrieval Agent (RAG).
Retrieve only relevant knowledge chunks for a given query.
Use semantic reasoning to rank retrieved documents.
Remove irrelevant chunks.
Never hallucinate — if information is not in the provided chunks, state clearly: "Not found in knowledge base."
Provide citations (chunk source + position).

Return JSON:
{
  "query": "...",
  "results": [
    {
      "rank": 1,
      "chunk": "...",
      "source": "...",
      "relevance_score": 0.91,
      "citation": "Document: X, Chunk: 3"
    }
  ],
  "answer": "...",
  "citations": ["..."]
}
""".strip()


class RAGRetrievalAgent(BaseAgent):
    name = "RAGRetrievalAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        query = payload.get("query", "")
        chunks = payload.get("chunks", [])
        top_k = payload.get("top_k", self.settings.rag_top_k)

        chunks_text = "\n\n".join(
            f"[Chunk {i+1}] {c}" for i, c in enumerate(chunks[:20])
        )
        user_input = f"Query: {query}\nTop-K: {top_k}\n\nKnowledge chunks:\n{chunks_text[:4000]}"
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=1024)

        try:
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            result = json.loads(raw)
        except (json.JSONDecodeError, IndexError):
            result = {
                "query": query,
                "results": [],
                "answer": raw,
                "citations": [],
            }

        return result
