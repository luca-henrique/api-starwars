from fastapi import APIRouter, Depends, Query, HTTPException, Security
from fastapi.security import APIKeyHeader
from typing import Optional
from app.services.swapi_service import swapi_service
from app.models.starwars import PeopleResponse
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

@router.get(
    "/people", 
    response_model=PeopleResponse,
    summary="List Star Wars Characters",
    description="Fetch a list of people from SWAPI with caching, searching, and sorting capabilities.",
    responses={
        200: {"description": "Successful retrieval of people list."},
        403: {"description": "Forbidden. Invalid or missing API Key."},
        500: {"description": "Internal Server Error or SWAPI unavailable."}
    }
)
async def read_people(
    page: int = Query(1, ge=1, description="Page number"),
    search: Optional[str] = Query(None, description="Search by name"),
    sort_by: Optional[str] = Query(None, description="Field to sort by (e.g. name, height)"),
    order: Optional[str] = Query("asc", regex="^(asc|desc)$", description="Order: asc or desc"),
    api_key: str = Depends(get_api_key)
):
    """
    Retrieve people from Star Wars API.
    Supports pagination (via SWAPI), searching (via SWAPI), and local sorting of the current page.
    """
    # Note: Sorting is applied to the page results returned by SWAPI because 
    # SWAPI does not support sorting. Global sorting would require fetching all pages.
    data = await swapi_service.get_people_processed(page=page, search=search)
    
    if sort_by:
        # Simple sorting logic for the current page
        reverse = (order == "desc")
        try:
            # Handle numeric sorting for height/mass if needed, but they are strings in SWAPI "172"
            # We try to convert to float for proper numeric sort if possible, else string sort
            def sort_key(person):
                val = getattr(person, sort_by, "")
                if sort_by in ["height", "mass"]:
                    try:
                        return float(val.replace(",", ""))
                    except ValueError:
                        return float('inf') # Push unknown to end
                return val

            data.results.sort(key=sort_key, reverse=reverse)
        except AttributeError:
            # If invalid sort field, ignore or raise. For robustness, ignore or plain sort.
            pass
            
    return data
