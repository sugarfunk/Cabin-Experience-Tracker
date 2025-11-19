"""
Application configuration using Pydantic Settings
"""
from typing import List, Optional
from pydantic_settings import BaseSettings
from pydantic import validator


class Settings(BaseSettings):
    """Application settings"""

    # API Settings
    API_V1_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "Mountain Cabin Review System"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "Comprehensive cabin tracking and review system"

    # Security
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10080  # 7 days

    # Database
    DATABASE_URL: str

    # Redis
    REDIS_URL: str

    # MinIO/S3
    MINIO_ENDPOINT: str
    MINIO_ACCESS_KEY: str
    MINIO_SECRET_KEY: str
    MINIO_BUCKET_NAME: str = "cabin-photos"
    MINIO_USE_SSL: bool = False

    # Admin Account (Phase 1)
    ADMIN_EMAIL: str
    ADMIN_PASSWORD: str

    # LLM Configuration
    ANTHROPIC_API_KEY: Optional[str] = None
    OPENAI_API_KEY: Optional[str] = None
    GOOGLE_API_KEY: Optional[str] = None
    OLLAMA_BASE_URL: Optional[str] = "http://localhost:11434"

    DEFAULT_LLM_PROVIDER: str = "claude"
    DEFAULT_LLM_MODEL: str = "claude-3-5-sonnet-20241022"

    # Application Settings
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]

    @validator("CORS_ORIGINS", pre=True)
    def parse_cors_origins(cls, v):
        if isinstance(v, str):
            return [i.strip() for i in v.split(",")]
        return v

    # Image Processing
    MAX_IMAGE_SIZE_MB: int = 10
    THUMBNAIL_SIZE: int = 300
    MEDIUM_SIZE: int = 1200
    LARGE_SIZE: int = 2400
    IMAGE_QUALITY: int = 85

    # Location Defaults
    DEFAULT_HOME_LOCATION: str = "33.7490,-84.3880"  # Atlanta, GA
    DISTANCE_UNIT: str = "miles"

    # Celery
    CELERY_BROKER_URL: str
    CELERY_RESULT_BACKEND: str

    class Config:
        env_file = ".env"
        case_sensitive = True


# Create settings instance
settings = Settings()
