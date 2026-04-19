"""
Services routes - for managing and searching services
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
import logging

from database import get_db
from schemas import Service, ServiceCreate, ServiceUpdate, SearchRequest, SearchResponse
from models import Service as ServiceModel
from services.location_service import LocationService
from services.mapping_service import MappingService

router = APIRouter()
logger = logging.getLogger(__name__)

location_service = LocationService()
mapping_service = MappingService()

@router.get("/", response_model=List[Service])
async def get_all_services(
    service_type: str = Query(None),
    city: str = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get all services with optional filters"""
    query = db.query(ServiceModel).filter(ServiceModel.is_active == True)
    
    if service_type:
        query = query.filter(ServiceModel.service_type == service_type)
    
    if city:
        query = query.filter(ServiceModel.city == city)
    
    services = query.offset(skip).limit(limit).all()
    return services

@router.get("/{service_id}", response_model=Service)
async def get_service(service_id: int, db: Session = Depends(get_db)):
    """Get a specific service by ID"""
    service = db.query(ServiceModel).filter(ServiceModel.id == service_id).first()
    
    if not service:
        raise HTTPException(status_code=404, detail="Service not found")
    
    return service

@router.post("/search", response_model=SearchResponse)
async def search_nearby_services(
    request: SearchRequest,
    db: Session = Depends(get_db)
):
    """Search for nearby services by location and type"""
    try:
        logger.info(f"Search request: lat={request.latitude}, lng={request.longitude}, type={request.service_type}, radius={request.radius_km}")
        
        # Get services from database
        services = location_service.find_nearby_services(
            latitude=request.latitude,
            longitude=request.longitude,
            service_type=request.service_type,
            radius_km=request.radius_km,
            limit=request.limit,
            db=db
        )
        
        logger.info(f"Found {len(services)} services for {request.service_type}")
        for s in services:
            logger.info(f"  - {s.name} ({s.service_type})")
        
        return SearchResponse(
            latitude=request.latitude,
            longitude=request.longitude,
            service_type=request.service_type,
            radius_km=request.radius_km,
            results=services,
            total_results=len(services)
        )
    
    except Exception as e:
        logger.error(f"Search error: {str(e)}")
        import traceback
        logger.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail="Search failed")

@router.post("/search-places", response_model=SearchResponse)
async def search_nearby_places(
    request: SearchRequest,
    db: Session = Depends(get_db)
):
    """Search for nearby places using Google Places API"""
    try:
        # Search using Google Maps API
        places = await mapping_service.search_places(
            latitude=request.latitude,
            longitude=request.longitude,
            place_type=request.service_type,
            radius_m=int(request.radius_km * 1000)
        )
        
        # Convert places to Service format
        services = [Service(
            id=place.get('id', 0),
            name=place.get('name', ''),
            service_type=request.service_type,
            latitude=place['geometry']['location']['lat'],
            longitude=place['geometry']['location']['lng'],
            address=place.get('vicinity', ''),
            city='',
            state='',
            postal_code='',
            rating=place.get('rating'),
            review_count=place.get('user_ratings_total', 0)
        ) for place in places]
        
        return SearchResponse(
            latitude=request.latitude,
            longitude=request.longitude,
            service_type=request.service_type,
            radius_km=request.radius_km,
            results=services,
            total_results=len(services)
        )
    
    except Exception as e:
        logger.error(f"Places search error: {str(e)}")
        raise HTTPException(status_code=500, detail="Places search failed")

@router.post("/", response_model=Service)
async def create_service(
    service: ServiceCreate,
    db: Session = Depends(get_db)
):
    """Create a new service"""
    try:
        db_service = ServiceModel(**service.dict())
        db.add(db_service)
        db.commit()
        db.refresh(db_service)
        return db_service
    
    except Exception as e:
        db.rollback()
        logger.error(f"Create service error: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to create service")

@router.put("/{service_id}", response_model=Service)
async def update_service(
    service_id: int,
    service_update: ServiceUpdate,
    db: Session = Depends(get_db)
):
    """Update a service"""
    db_service = db.query(ServiceModel).filter(ServiceModel.id == service_id).first()
    
    if not db_service:
        raise HTTPException(status_code=404, detail="Service not found")
    
    try:
        update_data = service_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_service, key, value)
        
        db.commit()
        db.refresh(db_service)
        return db_service
    
    except Exception as e:
        db.rollback()
        logger.error(f"Update service error: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to update service")

@router.delete("/{service_id}")
async def delete_service(service_id: int, db: Session = Depends(get_db)):
    """Delete a service"""
    db_service = db.query(ServiceModel).filter(ServiceModel.id == service_id).first()
    
    if not db_service:
        raise HTTPException(status_code=404, detail="Service not found")
    
    try:
        db_service.is_active = False
        db.commit()
        return {"message": "Service deleted successfully"}
    
    except Exception as e:
        db.rollback()
        logger.error(f"Delete service error: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to delete service")
