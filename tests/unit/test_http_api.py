import pytest
from httpx import ASGITransport, AsyncClient

from app.dependencies import get_example_repository
from app.domains.example.infrastructure.memory_repository import MemoryExampleRepository
from app.main import create_app


@pytest.mark.asyncio
async def test_health_and_example_flow() -> None:
    app = create_app()
    repository = MemoryExampleRepository()
    app.dependency_overrides[get_example_repository] = lambda: repository
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        assert (await client.get("/health")).json() == {"status": "UP"}
        created = await client.post("/api/v1/examples", json={"name": "first"})
        assert created.status_code == 201
        fetched = await client.get(f"/api/v1/examples/{created.json()['id']}")
        assert fetched.status_code == 200
        assert fetched.json()["name"] == "first"


@pytest.mark.asyncio
async def test_errors_have_stable_contract_and_request_id() -> None:
    app = create_app()
    repository = MemoryExampleRepository()
    app.dependency_overrides[get_example_repository] = lambda: repository
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/api/v1/examples/00000000-0000-0000-0000-000000000000")
    assert response.status_code == 404
    assert response.json()["code"] == "RESOURCE_NOT_FOUND"
    assert response.json()["request_id"]
    assert response.headers["X-Request-ID"] == response.json()["request_id"]
