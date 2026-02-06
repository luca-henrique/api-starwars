from fastapi import APIRouter, Depends, Query, HTTPException, Security
from fastapi.security import APIKeyHeader
from typing import Optional, Any
from app.services.swapi_service import swapi_service
from app.models.starwars import PeopleResponse, FilmsResponse, PlanetsResponse, StarshipsResponse
from app.core.config import settings

router = APIRouter()

api_key_header = APIKeyHeader(name="X-API-KEY", auto_error=False)

async def get_api_key(api_key_header: str = Security(api_key_header)):
    if api_key_header != settings.API_KEY:
        raise HTTPException(
            status_code=403,
            detail="Could not validate credentials",
        )
    return api_key_header

# --- Helper for sorting ---
def sort_results(data: Any, sort_by: Optional[str], order: str):
    """
    Helper function to sort results for any resource response.
    """
    if not sort_by:
        return data
        
    reverse = (order == "desc")
    try:
        def sort_key(item):
            val = getattr(item, sort_by, "")
            # Naive approach to numeric sorting based on field names commonly used in star wars
            # Adjust as necessary if more fields need numeric sort
            if sort_by in ["height", "mass", "rotation_period", "orbital_period", "diameter", "surface_water", "population", "episode_id", "cost_in_credits", "length", "max_atmosphering_speed", "crew", "passengers", "cargo_capacity", "average_height", "average_lifespan"]:
                try:
                    return float(str(val).replace(",", "").replace("unknown", "inf"))
                except ValueError:
                    return float('inf') 
            return val

        data.results.sort(key=sort_key, reverse=reverse)
    except AttributeError:
        pass
    
    return data

# --- Endpoint Factory/Logic ---
# Since FastAPI needs explicit decorators for OpenAPI, we keep separate functions
# but use shared logic inside.

async def generic_read_resource(
    resource_name: str,
    response_model: Any,
    page: int,
    search: Optional[str],
    sort_by: Optional[str],
    order: str
):
    data = await swapi_service.get_processed_resource(
        resource=resource_name, 
        response_model=response_model, 
        page=page, 
        search=search
    )
    return sort_results(data, sort_by, order)


@router.get(
    "/people", 
    response_model=PeopleResponse,
    summary="List Star Wars Characters",
    description="Fetch a list of people from SWAPI with caching, searching, and sorting capabilities.",
    tags=["People"],
    responses={
        403: {"description": "Could not validate credentials"}
    }
)
async def read_people(
    page: int = Query(1, ge=1),
    search: Optional[str] = Query(None),
    sort_by: Optional[str] = Query(None),
    order: Optional[str] = Query("asc", regex="^(asc|desc)$"),
    api_key: str = Depends(get_api_key)
):
    return await generic_read_resource("people", PeopleResponse, page, search, sort_by, order)

@router.get(
    "/films", 
    response_model=FilmsResponse,
    summary="List Star Wars Films",
    description="Fetch a list of films from SWAPI.",
    tags=["Films"],
    responses={
        403: {"description": "Could not validate credentials"}
    }
)
async def read_films(
    page: int = Query(1, ge=1),
    search: Optional[str] = Query(None),
    sort_by: Optional[str] = Query(None),
    order: Optional[str] = Query("asc", regex="^(asc|desc)$"),
    api_key: str = Depends(get_api_key)
):
    return await generic_read_resource("films", FilmsResponse, page, search, sort_by, order)

@router.get(
    "/planets", 
    response_model=PlanetsResponse,
    summary="List Star Wars Planets",
    description="Fetch a list of planets from SWAPI.",
    tags=["Planets"],
    responses={
        403: {"description": "Could not validate credentials"}
    }
)
async def read_planets(
    page: int = Query(1, ge=1),
    search: Optional[str] = Query(None),
    sort_by: Optional[str] = Query(None),
    order: Optional[str] = Query("asc", regex="^(asc|desc)$"),
    api_key: str = Depends(get_api_key)
):
    return await generic_read_resource("planets", PlanetsResponse, page, search, sort_by, order)

@router.get(
    "/starships", 
    response_model=StarshipsResponse,
    summary="List Star Wars Starships",
    description="Fetch a list of starships from SWAPI.",
    tags=["Starships"],
    responses={
        403: {"description": "Could not validate credentials"}
    }
)
async def read_starships(
    page: int = Query(1, ge=1),
    search: Optional[str] = Query(None),
    sort_by: Optional[str] = Query(None),
    order: Optional[str] = Query("asc", regex="^(asc|desc)$"),
    api_key: str = Depends(get_api_key)
):
    return await generic_read_resource("starships", StarshipsResponse, page, search, sort_by, order)
