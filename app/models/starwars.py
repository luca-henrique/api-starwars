from pydantic import BaseModel
from typing import List, Optional

# --- Shared Bases ---
class ResourceBase(BaseModel):
    created: str
    edited: str
    url: str

# --- People ---
class PersonBase(ResourceBase):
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

class Person(PersonBase):
    pass

class PeopleResponse(BaseModel):
    count: int
    next: Optional[str] = None
    previous: Optional[str] = None
    results: List[Person]

# --- Planets ---
class PlanetBase(ResourceBase):
    name: str
    rotation_period: str
    orbital_period: str
    diameter: str
    climate: str
    gravity: str
    terrain: str
    surface_water: str
    population: str
    residents: List[str] = []
    films: List[str] = []

class Planet(PlanetBase):
    pass

class PlanetsResponse(BaseModel):
    count: int
    next: Optional[str] = None
    previous: Optional[str] = None
    results: List[Planet]

# --- Films ---
class FilmBase(ResourceBase):
    title: str
    episode_id: int
    opening_crawl: str
    director: str
    producer: str
    release_date: str
    characters: List[str] = []
    planets: List[str] = []
    starships: List[str] = []
    vehicles: List[str] = []
    species: List[str] = []

class Film(FilmBase):
    pass

class FilmsResponse(BaseModel):
    count: int
    next: Optional[str] = None
    previous: Optional[str] = None
    results: List[Film]

# --- Starships ---
class StarshipBase(ResourceBase):
    name: str
    model: str
    manufacturer: str
    cost_in_credits: str
    length: str
    max_atmosphering_speed: str
    crew: str
    passengers: str
    cargo_capacity: str
    consumables: str
    hyperdrive_rating: str
    MGLT: str
    starship_class: str
    pilots: List[str] = []
    films: List[str] = []

class Starship(StarshipBase):
    pass

class StarshipsResponse(BaseModel):
    count: int
    next: Optional[str] = None
    previous: Optional[str] = None
    results: List[Starship]
