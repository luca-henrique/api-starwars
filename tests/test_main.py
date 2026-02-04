import pytest
from httpx import AsyncClient
from app.main import app
from app.core.config import settings
import respx
from httpx import Response

@pytest.fixture
def anyio_backend():
    return 'asyncio'

@pytest.mark.asyncio
async def test_health_check():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

@pytest.mark.asyncio
async def test_get_people_no_auth():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get(f"{settings.API_V1_STR}/people")
    assert response.status_code == 403

@pytest.mark.asyncio
@respx.mock
async def test_get_people_success():
    # Mock external SWAPI call
    mock_response = {
        "count": 1,
        "next": None,
        "previous": None,
        "results": [
            {
                "name": "Luke Skywalker",
                "height": "172",
                "mass": "77",
                "hair_color": "blond",
                "skin_color": "fair",
                "eye_color": "blue",
                "birth_year": "19BBY",
                "gender": "male",
                "homeworld": "https://swapi.dev/api/planets/1/",
                "films": [],
                "species": [],
                "vehicles": [],
                "starships": [],
                "created": "2014-12-09T13:50:51.644000Z",
                "edited": "2014-12-20T21:17:56.891000Z",
                "url": "https://swapi.dev/api/people/1/"
            }
        ]
    }
    respx.get(f"{settings.SWAPI_BASE_URL}/people/?page=1").mock(return_value=Response(200, json=mock_response))

    headers = {"X-API-KEY": settings.API_KEY}
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.get(f"{settings.API_V1_STR}/people?page=1", headers=headers)
    
    assert response.status_code == 200
    data = response.json()
    assert data["count"] == 1
    assert data["results"][0]["name"] == "Luke Skywalker"
