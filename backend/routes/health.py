"""
Health check routes
"""

from fastapi import APIRouter
from schemas import HealthResponse
from config import settings

router = APIRouter()

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version=settings.API_VERSION,
        environment=settings.ENVIRONMENT
    )

@router.get("/ready", response_model=HealthResponse)
async def readiness_check():
    """Readiness check endpoint for Kubernetes"""
    return HealthResponse(
        status="ready",
        version=settings.API_VERSION,
        environment=settings.ENVIRONMENT
    )
