from __future__ import annotations

from typing import Any

from app.core.json_utils import parse_json_object
from app.services.ollama_client import OllamaClient, OllamaClientError

OLLAMA_TEST_PROMPT = """Return only this valid JSON object:
{
  "message": "Hello from Ollama",
  "status": "ok"
}
"""


class AnalysisService:
    def __init__(self, ollama_client: OllamaClient | None = None) -> None:
        self._ollama = ollama_client or OllamaClient()

    def health(self) -> bool:
        return self._ollama.health()

    def run_ollama_test(self) -> tuple[dict[str, Any], dict[str, Any]]:
        full_response = self._ollama.generate(
            prompt=OLLAMA_TEST_PROMPT,
            output_format="json",
            temperature=0,
        )
        raw_response = str(full_response.get("response", ""))
        parsed_response = parse_json_object(raw_response)
        return parsed_response, full_response


__all__ = ["AnalysisService", "OllamaClientError"]
