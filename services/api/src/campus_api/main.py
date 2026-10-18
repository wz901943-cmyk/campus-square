"""Loopback-only development entry point. Readiness fails until services exist."""

import os

from fastapi import FastAPI
from fastapi.responses import JSONResponse


def create_app() -> FastAPI:
    if os.environ.get("CAMPUS_PROFILE", "skeleton") != "skeleton":
        raise RuntimeError(
            "Only skeleton profile is implemented; real environment setup is pending"
        )
    app = FastAPI(
        title="Campus Square engineering skeleton",
        version="0.0.0",
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
    )

    @app.get("/health/live", include_in_schema=False)
    async def live() -> dict[str, str]:
        return {"status": "ok", "scope": "process_only"}

    @app.get("/health/ready", include_in_schema=False)
    async def ready() -> JSONResponse:
        return JSONResponse(
            status_code=503,
            content={"status": "not_ready", "reason": "external_services_not_configured"},
        )

    return app


app = create_app()
