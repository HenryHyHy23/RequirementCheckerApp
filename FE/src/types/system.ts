export interface RootResponse {
  message: string
}

export interface HealthResponse {
  backend: string
  ollama: boolean
}

export interface OllamaTestResponse {
  response: Record<string, unknown>
  full: Record<string, unknown>
}
