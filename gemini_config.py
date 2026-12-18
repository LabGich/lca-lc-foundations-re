import os
from typing import Any

from langchain.chat_models import init_chat_model


GEMINI_OPENAI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
DEFAULT_GEMINI_MODEL = "gemini-4-hydrogen"


def init_gemini_chat_model(model: str | None = None, **model_kwargs: Any):
    model_name = model or os.getenv("GEMINI_MODEL", DEFAULT_GEMINI_MODEL)

    if os.getenv("LANGSMITH_GATEWAY", "").lower() not in {"", "false", "0", "no"}:
        return init_chat_model(model_name, model_provider="google_genai", **model_kwargs)

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key or any(marker in api_key.lower() for marker in ("your_", "your-", "_here", "...", "<", ">")):
        raise ValueError("Set a valid GEMINI_API_KEY before initializing a Gemini chat model.")

    model_kwargs.setdefault("use_responses_api", False)
    return init_chat_model(
        f"openai:{model_name}",
        api_key=api_key,
        base_url=GEMINI_OPENAI_BASE_URL,
        **model_kwargs,
    )
