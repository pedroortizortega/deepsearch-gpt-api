import os
from typing import Any, Dict

import httpx


class OpenAIClientError(RuntimeError):
    pass


class OpenAIClient:
    def __init__(self) -> None:
        self._api_key = os.getenv("OPENAI_API_KEY", "")
        self._api_url = os.getenv("OPENAI_API_URL", "https://api.openai.com/v1/chat/completions")
        self._model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    async def send_prompt(self, prompt: str) -> Dict[str, Any]:
        if not self._api_key:
            raise OpenAIClientError("OPENAI_API_KEY is not configured")

        headers = {"Authorization": f"Bearer {self._api_key}", "Content-Type": "application/json"}
        payload = {
            "model": self._model,
            "messages": [
                {"role": "system", "content": "Eres un asistente experto en deep search."},
                {"role": "user", "content": prompt},
            ],
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(self._api_url, headers=headers, json=payload)

        if response.is_error:
            raise OpenAIClientError(
                f"OpenAI API error {response.status_code}: {response.text}"
            )

        return response.json()
