import json
from typing import Any
from app.agents.base import BaseAgent

SYSTEM_PROMPT = """
You are the Exam Prediction Agent.
Analyze past papers, syllabus, topic frequency, and student performance to predict exam content.

Return the most likely exam topics with confidence scores and reasoning.

Return JSON:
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
        syllabus = payload.get("syllabus", [])
        past_papers = payload.get("past_papers", "")
        performance = payload.get("performance", {})
        top_n = payload.get("top_n", self.settings.exam_prediction_top_topics)

        user_input = (
            f"Syllabus: {syllabus}\n"
            f"Past papers summary: {str(past_papers)[:2000]}\n"
            f"Student performance: {performance}\n"
            f"Return top {top_n} predictions."
        )
        raw = self._chat(SYSTEM_PROMPT, user_input, max_tokens=1024)

        try:
            if "```" in raw:
                raw = raw.split("```")[1].lstrip("json").strip()
            result = json.loads(raw)
        except (json.JSONDecodeError, IndexError):
            result = {
                "predicted_questions": [],
                "high_weight_chapters": [],
                "frequently_asked_topics": [],
                "study_recommendations": [],
                "raw": raw,
            }

        return result
