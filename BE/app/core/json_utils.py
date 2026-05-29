from __future__ import annotations

import json
from json import JSONDecodeError
from typing import Any


def parse_json_object(raw_text: str) -> dict[str, Any]:
    """
    Parse a JSON object from model output.
    Raises ValueError when output is empty or invalid.
    """
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValueError("Empty model response")

    try:
        parsed = json.loads(cleaned)
    except JSONDecodeError as exc:
        raise ValueError("Model response is not valid JSON") from exc

    if not isinstance(parsed, dict):
        raise ValueError("Expected a JSON object")

    return parsed
