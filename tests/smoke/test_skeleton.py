"""Engineering behavior only; not M1 business acceptance."""

import asyncio

import pytest
from campus_api.main import create_app
from campus_worker.__main__ import main as worker_main
from httpx import ASGITransport, AsyncClient


def test_health_does_not_claim_external_readiness():
    async def check():
        async with AsyncClient(
            transport=ASGITransport(app=create_app()), base_url="http://skeleton"
        ) as client:
            assert (await client.get("/health/live")).json() == {
                "status": "ok",
                "scope": "process_only",
            }
            ready = await client.get("/health/ready")
            assert ready.status_code == 503
            assert ready.json()["reason"] == "external_services_not_configured"
            for path in ("/login", "/posts", "/openapi.json"):
                assert (await client.get(path)).status_code == 404

    asyncio.run(check())


@pytest.mark.parametrize("profile", ["dev", "test", "prod", "unknown"])
def test_unconfigured_environment_refused(monkeypatch, profile):
    monkeypatch.setenv("CAMPUS_PROFILE", profile)
    with pytest.raises(RuntimeError, match="Only skeleton"):
        create_app()


def test_worker_has_no_implicit_broker(capsys):
    assert worker_main() == 2
    assert '"broker": "not_configured"' in capsys.readouterr().out
