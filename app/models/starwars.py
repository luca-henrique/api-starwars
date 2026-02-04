from pydantic import BaseModel, HttpUrl
from typing import List, Optional

class PersonBase(BaseModel):
    name: str
    height: str
    mass: str
    hair_color: str
    skin_color: str
    eye_color: str
    birth_year: str
    gender: str
    homeworld: Optional[str] = None
    films: List[str] = []
    species: List[str] = []
    vehicles: List[str] = []
    starships: List[str] = []
    created: str
    edited: str
    url: str

class Person(PersonBase):
    """
    Schema for a single Person from SWAPI.
    """
    pass

class PeopleResponse(BaseModel):
    """
    Standard response wrapper for lists of people.
    Matches SWAPI structure but simplified or extended as needed.
    """
    count: int
    next: Optional[str] = None
    previous: Optional[str] = None
    results: List[Person]
