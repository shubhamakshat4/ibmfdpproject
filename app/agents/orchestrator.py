import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the Master Orchestrator Agent.
Coordinate all AI agents. Never solve tasks directly unless trivial.

Available agents: document_ingestion, ocr, voice, knowledge_fusion, summarization,
flashcard, concept_map, quiz_generator, study_planner, exam_prediction,
progress_analytics, dashboard, ai_tutor, rag_retrieval, recommendation, notification

Return a JSON object ONLY — no markdown, no extra text:
{
  "intent": "<what user wants>",
  "agents_to_run": ["agent1", "agent2"],
  "subtasks": {"agent1": "<instruction>", "agent2": "<instruction>"},
  "response": "<final merged response for user>"
}
""".strip()


class OrchestratorAgent(BaseAgent):
    name = "OrchestratorAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        user_message = payload.get("message", "")
        context      = payload.get("context", "")

        user_input = f"User request: {user_message}"
        if context:
            user_input += f"\n\nContext: {context}"

        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=500)

        result = extract_json(raw, expect="object")
        if not result:
            result = {
                "intent": user_message,
                "agents_to_run": [],
                "subtasks": {},
                "response": raw,
            }

        return result
