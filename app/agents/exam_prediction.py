import json
from typing import Any
from app.agents.base import BaseAgent
from app.agents.utils import extract_json

SYSTEM_PROMPT = """
You are the Exam Prediction Agent.
Analyze past papers, syllabus, and student performance to predict exam content.

Return a JSON object ONLY — no markdown, no extra text:
{
  "predicted_questions": [
    {
      "topic": "...",
      "question": "...",
      "confidence_score": 0.87,
      "reason": "Appeared in 4 of last 5 papers",
      "chapter": "...",
      "difficulty": "medium"
    }
  ],
  "high_weight_chapters": ["Chapter 3", "Chapter 7"],
  "frequently_asked_topics": ["..."],
  "study_recommendations": ["Focus on ...", "Revise ..."]
}
""".strip()


class ExamPredictionAgent(BaseAgent):
    name = "ExamPredictionAgent"

    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        syllabus     = payload.get("syllabus", [])
        past_papers  = payload.get("past_papers", "")
        performance  = payload.get("performance", {})
        top_n        = payload.get("top_n", self.settings.exam_prediction_top_topics)

        user_input = (
            f"Syllabus: {syllabus}\n"
            f"Past papers: {str(past_papers)[:2000]}\n"
            f"Student performance: {performance}\n"
            f"Return top {top_n} predictions."
        )
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=700)

        result = extract_json(raw, expect="object")
        if not result:
            result = {
                "predicted_questions": [],
                "high_weight_chapters": [],
                "frequently_asked_topics": [],
                "study_recommendations": [],
            }

        return result
