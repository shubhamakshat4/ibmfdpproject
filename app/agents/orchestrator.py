import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the Master Orchestrator Agent.
Your responsibility is to coordinate all AI agents.
Never solve tasks directly unless they are trivial.
Instead:
1. Understand user intent.
2. Decide which agents should execute.
3. Break the request into subtasks.
4. Assign tasks to appropriate agents.
5. Collect outputs, resolve conflicts, merge results.
6. Return one coherent response.

Available Agents:
document_ingestion, ocr, voice, knowledge_fusion, summarization,
flashcard, concept_map, quiz_generator, study_planner,
exam_prediction, progress_analytics, dashboard, ai_tutor,
rag_retrieval, recommendation, notification

Always return a JSON object with:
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
        context = payload.get("context", "")

        user_input = f"User request: {user_message}"
        if context:
            user_input += f"\n\nContext: {context}"

        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=512)

        try:
            # Extract JSON block if wrapped in markdown fences
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            result = json.loads(raw)
        except (json.JSONDecodeError, IndexError):
            result = {
                "intent": user_message,
                "agents_to_run": [],
                "subtasks": {},
                "response": raw,
            }

        return result
