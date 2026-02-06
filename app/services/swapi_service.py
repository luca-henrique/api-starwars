import httpx
from typing import List, Optional, Type
from cachetools import TTLCache
from app.core.config import settings
from pydantic import BaseModel

# Initialize cache with settings
cache = TTLCache(maxsize=settings.CACHE_MAXSIZE, ttl=settings.CACHE_TTL)

class SwapiService:
    def __init__(self):
        self.base_url = settings.SWAPI_BASE_URL
        self.client = httpx.AsyncClient(timeout=10.0)

    async def close(self):
        await self.client.aclose()

    async def _get_resource_page(self, resource: str, page: int = 1, search: Optional[str] = None) -> dict:
        """
        Generic method to fetch list of resources from SWAPI.
        """
        # Create a cache key unique to resource + params
        cache_key = f"{resource}_page_{page}_search_{search}"
        
        if cache_key in cache:
            return cache[cache_key]

        params = {"page": page}
        if search:
            params["search"] = search

        try:
            response = await self.client.get(f"{self.base_url}/{resource}/", params=params)
            response.raise_for_status()
            data = response.json()
            
            # Cache the raw dictionary response
            cache[cache_key] = data
            return data
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                return {"count": 0, "next": None, "previous": None, "results": []}
            raise e

    async def get_processed_resource(self, resource: str, response_model: Type[BaseModel], page: int = 1, search: Optional[str] = None) -> BaseModel:
        """
        Generic public method to get processed list of any resource.
        """
        data = await self._get_resource_page(resource=resource, page=page, search=search)
        return response_model(**data)

swapi_service = SwapiService()
