from __future__ import annotations

from typing import Any

import requests

from app.core.config import get_settings


class OllamaClientError(Exception):
    pass


class OllamaClient:
    def __init__(self) -> None:
        self.settings = get_settings()

    def _build_url(self, path: str) -> str:
        return f"{self.settings.ollama_base_url.rstrip('/')}{path}"

    def health(self) -> bool:
        try:
            response = requests.get(self._build_url("/api/tags"), timeout=5)
            return response.status_code == 200
        except requests.RequestException:
            return False

    def generate(
        self,
        prompt: str,
        system: str | None = None,
        *,
        output_format: str | None = "json",
        temperature: float = 0.1,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "model": self.settings.ollama_model,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": temperature},
        }

        if output_format:
            payload["format"] = output_format
        if system:
            payload["system"] = system

        try:
            response = requests.post(
                self._build_url("/api/generate"),
                json=payload,
                timeout=self.settings.ollama_timeout_seconds,
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as exc:
            raise OllamaClientError(f"Ollama request failed: {exc}") from exc
        except ValueError as exc:
            raise OllamaClientError("Ollama returned invalid JSON response") from exc
