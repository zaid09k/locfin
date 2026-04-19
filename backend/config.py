"""
Configuration settings for the application
"""

import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Application settings"""
    
    # API Configuration
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    DEBUG: bool = ENVIRONMENT == "development"
    API_TITLE: str = "Location-Based Service Finder"
    API_VERSION: str = "1.0.0"
    
    # Database Configuration
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "sqlite:///./locfin.db"
    )
    
    # Google Maps API
    GOOGLE_MAPS_API_KEY: str = os.getenv("GOOGLE_MAPS_API_KEY", "")
    
    # AWS Configuration
    AWS_REGION: str = os.getenv("AWS_REGION", "us-east-1")
    AWS_ACCESS_KEY_ID: str = os.getenv("AWS_ACCESS_KEY_ID", "")
    AWS_SECRET_ACCESS_KEY: str = os.getenv("AWS_SECRET_ACCESS_KEY", "")
    
    # Server Configuration
    PORT: int = int(os.getenv("PORT", 8000))
    HOST: str = os.getenv("HOST", "0.0.0.0")
    
    # Service Types
    SERVICE_TYPES: list = [
        "restaurant",
        "hospital",
        "atm",
        "pharmacy",
        "gas_station",
        "parking",
        "hotel"
    ]
    
    # Search Configuration
    DEFAULT_RADIUS_KM: float = 5.0
    MAX_RADIUS_KM: float = 50.0
    DEFAULT_RESULTS: int = 10
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
