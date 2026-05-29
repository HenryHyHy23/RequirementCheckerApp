from fastapi import FastAPI

from app.api.routes import router as system_router


def create_app() -> FastAPI:
    app = FastAPI(title="RequirementLens API")
    app.include_router(system_router)
    return app


app = create_app()
