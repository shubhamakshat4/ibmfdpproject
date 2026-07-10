from abc import ABC, abstractmethod
from typing import Any, Iterator
import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

from app.config import get_settings

settings = get_settings()
_model = None


def _build_model():
    from ibm_watsonx_ai import Credentials
    from ibm_watsonx_ai.foundation_models import ModelInference
    credentials = Credentials(api_key=settings.watsonx_api_key, url=settings.watsonx_url)
    return ModelInference(
        model_id=settings.watsonx_model_id,
        credentials=credentials,
        project_id=settings.watsonx_project_id,
    )


def get_model():
    global _model
    if _model is None:
        _model = _build_model()
    return _model


class BaseAgent(ABC):
    name: str = "BaseAgent"

    def __init__(self):
        self.settings = settings

    def _chat(self, system_prompt: str, user_message: str, max_tokens: int = 300) -> str:
        """Blocking chat — returns full response string. Keep max_tokens low."""
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            result = get_model().chat(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user",   "content": user_message},
                ],
                params={"max_tokens": max_tokens, "temperature": 0.3},
            )
        return result["choices"][0]["message"]["content"].strip()

    def _stream(self, system_prompt: str, user_message: str, max_tokens: int = 400) -> Iterator[str]:
        """Streaming chat — yields text chunks as they arrive from watsonx."""
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            for chunk in get_model().chat_stream(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user",   "content": user_message},
                ],
                params={"max_tokens": max_tokens, "temperature": 0.3},
            ):
                try:
                    delta = chunk["choices"][0]["delta"].get("content", "")
                    if delta:
                        yield delta
                except Exception:
                    pass

    @abstractmethod
    def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        ...
