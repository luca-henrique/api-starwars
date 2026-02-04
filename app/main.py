from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.routers import v1_endpoints

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="API Proxy for Star Wars API (SWAPI) with caching and filtering.",
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS Configuration
origins = ["*"] # Adjust for production

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(v1_endpoints.router, prefix=settings.API_V1_STR, tags=["people"])

@app.get("/health")
async def health_check():
    return {"status": "ok"}
