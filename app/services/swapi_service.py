import httpx
from typing import List, Optional
from cachetools import TTLCache, cached
from app.core.config import settings
from app.models.starwars import PeopleResponse, Person

# Initialize cache with settings
cache = TTLCache(maxsize=settings.CACHE_MAXSIZE, ttl=settings.CACHE_TTL)

class SwapiService:
    def __init__(self):
        self.base_url = settings.SWAPI_BASE_URL
        self.client = httpx.AsyncClient(timeout=10.0)

    async def close(self):
        await self.client.aclose()

    async def get_all_people(self, page: int = 1, search: Optional[str] = None) -> dict:
        """
        Fetch people from SWAPI. 
        Note: Caching handled by the @cached decorator on a helper or manual cache check to support async properly if needed.
        Since cachetools @cached is synchronous by default, we can use an async wrapper or manual check.
        For simplicity and effectiveness in this async context without complex libs, let's look up manually.
        """
        # Create a cache key based on params
        cache_key = f"people_page_{page}_search_{search}"
        
        if cache_key in cache:
            return cache[cache_key]

        params = {"page": page}
        if search:
            params["search"] = search

        try:
            response = await self.client.get(f"{self.base_url}/people/", params=params)
            response.raise_for_status()
            data = response.json()
            
            # Cache the raw dictionary response
            cache[cache_key] = data
            return data
        except httpx.HTTPStatusError as e:
            # Handle 404 for page out of range specifically if needed, or propagate
            if e.response.status_code == 404:
                return {"count": 0, "next": None, "previous": None, "results": []}
            raise e

    async def get_people_processed(self, page: int = 1, search: Optional[str] = None) -> PeopleResponse:
        """
        Get processed list of people. 
        SWAPI handles search and pagination. 
        Sorting is NOT supported by SWAPI, so if we need to sort ALL results, we'd need to fetch ALL pages.
        However, for a proxy preserving pagination, best effort is to sort the CURRENT PAGE or 
        clarify requirements. The task allows 'ordering the result'.
        
        If we stick to proxying SWAPI behavior, we paginate what they give us.
        If we want to sort globally, we must fetch everything (expensive/slow).
        Assumed approach: Sort 'the result' means sorting the returned page for now, 
        OR functionality to fetch more if specifically asked (but that kills performance).
        
        Let's implement page-level processing here.
        """
        data = await self.get_all_people(page=page, search=search)
        return PeopleResponse(**data)

swapi_service = SwapiService()
