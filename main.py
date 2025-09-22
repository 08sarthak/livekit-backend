from fastapi import FastAPI
from routers.agents import router as agents_router


def create_app() -> FastAPI:
    app = FastAPI(title="Voice Agent API", version="0.1.0")
    app.include_router(agents_router, prefix="/agents", tags=["agents"])
    return app


app = create_app()


