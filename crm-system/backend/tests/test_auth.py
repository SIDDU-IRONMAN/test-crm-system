import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.core.config import settings

@pytest.mark.asyncio
async def test_login_success():
    # Note: This assumes the seed script was run or an admin exists in crm.db
    # For a real CI/CD, we'd use a separate test database.
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.post(
            f"{settings.API_V1_STR}/login/access-token",
            data={"username": "admin@example.com", "password": "password123"}
        )
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"

@pytest.mark.asyncio
async def test_login_failure():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.post(
            f"{settings.API_V1_STR}/login/access-token",
            data={"username": "wrong@example.com", "password": "wrongpassword"}
        )
    assert response.status_code == 400
    assert response.json()["detail"] == "Incorrect email or password"
