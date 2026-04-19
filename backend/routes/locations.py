"""
Locations routes - for geocoding and location services
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import logging

from database import get_db
from schemas import LocationRequest, LocationResponse
from services.location_service import LocationService

router = APIRouter()
logger = logging.getLogger(__name__)
location_service = LocationService()

@router.post("/geocode", response_model=LocationResponse)
async def geocode_location(request: LocationRequest):
    """Convert latitude/longitude to address"""
    try:
        location_info = await location_service.reverse_geocode(
            latitude=request.latitude,
            longitude=request.longitude
        )
        
        return LocationResponse(
            latitude=request.latitude,
            longitude=request.longitude,
            address=location_info.get('address', ''),
            city=location_info.get('city', ''),
            state=location_info.get('state', ''),
            country=location_info.get('country', '')
        )
    
    except Exception as e:
        logger.error(f"Geocoding error: {str(e)}")
        raise HTTPException(status_code=500, detail="Geocoding failed")

@router.post("/validate")
async def validate_location(request: LocationRequest):
    """Validate location coordinates"""
    try:
        is_valid = location_service.validate_coordinates(
            latitude=request.latitude,
            longitude=request.longitude
        )
        
        return {"valid": is_valid}
    
    except Exception as e:
        logger.error(f"Validation error: {str(e)}")
        raise HTTPException(status_code=500, detail="Validation failed")

@router.post("/distance")
async def calculate_distance(
    lat1: float,
    lon1: float,
    lat2: float,
    lon2: float
):
    """Calculate distance between two points"""
    try:
        distance_km = location_service.calculate_distance(
            lat1=lat1,
            lon1=lon1,
            lat2=lat2,
            lon2=lon2
        )
        
        return {"distance_km": distance_km}
    
    except Exception as e:
        logger.error(f"Distance calculation error: {str(e)}")
        raise HTTPException(status_code=500, detail="Distance calculation failed")
