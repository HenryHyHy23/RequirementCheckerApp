from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.models.schemas import HealthResponse, OllamaTestResponse, RootResponse
from app.services.analysis_service import AnalysisService, OllamaClientError

router = APIRouter(tags=["system"])
_analysis_service = AnalysisService()


@router.get("/", response_model=RootResponse)
def root() -> RootResponse:
    return RootResponse(message="RequirementLens Backend is running")


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(backend="ok", ollama=_analysis_service.health())


@router.get("/ollama-test-json", response_model=OllamaTestResponse)
def ollama_test_json() -> OllamaTestResponse:
    try:
        parsed_response, full_response = _analysis_service.run_ollama_test()
        return OllamaTestResponse(response=parsed_response, full=full_response)
    except (ValueError, OllamaClientError) as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc


@router.get("/ollama-test", response_model=OllamaTestResponse)
def ollama_test() -> OllamaTestResponse:
    return ollama_test_json()
