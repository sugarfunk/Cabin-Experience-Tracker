"""
Main FastAPI application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager

from app.core.config import settings
from app.database import engine, Base
from app.api.routes import cabins, reviews, trips, photos, analytics, ai, collections


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for startup and shutdown events
    """
    # Startup
    print("🚀 Starting Mountain Cabin Review System...")
    print(f"Environment: {settings.ENVIRONMENT}")
    print(f"Debug: {settings.DEBUG}")

    # Create database tables
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created/verified")

    yield

    # Shutdown
    print("👋 Shutting down Mountain Cabin Review System...")


# Create FastAPI app
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description=settings.DESCRIPTION,
    lifespan=lifespan,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json",
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(
    cabins.router,
    prefix=f"{settings.API_V1_PREFIX}/cabins",
    tags=["cabins"]
)
app.include_router(
    reviews.router,
    prefix=f"{settings.API_V1_PREFIX}/reviews",
    tags=["reviews"]
)
app.include_router(
    trips.router,
    prefix=f"{settings.API_V1_PREFIX}/trips",
    tags=["trips"]
)
app.include_router(
    photos.router,
    prefix=f"{settings.API_V1_PREFIX}/photos",
    tags=["photos"]
)
app.include_router(
    analytics.router,
    prefix=f"{settings.API_V1_PREFIX}/analytics",
    tags=["analytics"]
)
app.include_router(
    ai.router,
    prefix=f"{settings.API_V1_PREFIX}/ai",
    tags=["ai"]
)
app.include_router(
    collections.router,
    prefix=f"{settings.API_V1_PREFIX}/collections",
    tags=["collections"]
)


# Root endpoint
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "status": "running",
        "docs": "/api/docs"
    }


# Health check endpoint
@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}
