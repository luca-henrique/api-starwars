from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Star Wars API Proxy"
    
    # Security
    API_KEY: str = Field(default="mysecretapikey", description="API Key for header authentication")
    
    # External Services
    SWAPI_BASE_URL: str = Field(default="https://swapi.dev/api", description="Base URL for SWAPI")
    
    # Caching
    CACHE_TTL: int = Field(default=300, description="Cache TTL in seconds")
    CACHE_MAXSIZE: int = Field(default=100, description="Max items in cache")

settings = Settings()
