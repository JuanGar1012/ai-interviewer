from __future__ import annotations

import logging

import httpx

from app.core.config import get_settings

logger = logging.getLogger(__name__)


class OllamaService:
    def __init__(self) -> None:
        self.settings = get_settings()

    async def chat(
        self,
        *,
        model: str,
        system_prompt: str,
        user_prompt: str,
        temperature: float = 0.2,
        response_format: str | None = None,
    ) -> str:
        payload = {
            "model": model,
            "stream": False,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "options": {
                "temperature": temperature,
            },
        }
        if response_format:
            payload["format"] = response_format

        try:
            async with httpx.AsyncClient(timeout=90.0) as client:
                response = await client.post(f"{self.settings.ollama_base_url}/api/chat", json=payload)
                response.raise_for_status()
                data = response.json()
                return data.get("message", {}).get("content", "").strip()
        except Exception as exc:  # pragma: no cover
            logger.warning("Ollama request failed for model '%s': %s", model, exc)
            return self._offline_fallback(model=model, user_prompt=user_prompt, response_format=response_format)

    @staticmethod
    def _offline_fallback(*, model: str, user_prompt: str, response_format: str | None) -> str:
        if response_format == "json":
            return "{}"
        return f"[offline:{model}] {user_prompt[:300]}"

