import type { HealthResponse, OllamaTestResponse, RootResponse } from '../types/system'
import { requestJson } from './httpClient'

export function fetchRootMessage(): Promise<RootResponse> {
  return requestJson<RootResponse>('/')
}

export function fetchHealthStatus(): Promise<HealthResponse> {
  return requestJson<HealthResponse>('/health')
}

export function runOllamaTest(): Promise<OllamaTestResponse> {
  return requestJson<OllamaTestResponse>('/ollama-test-json')
}
