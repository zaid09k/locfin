"""
Pydantic schemas for request/response validation
"""

from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, List
from datetime import datetime

class ServiceBase(BaseModel):
    """Base schema for Service"""
    name: str = Field(..., min_length=1, max_length=255)
    service_type: str = Field(..., min_length=1, max_length=50)
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    address: str = Field(..., min_length=1, max_length=500)
    city: str = Field(..., min_length=1, max_length=100)
    state: str = Field(..., min_length=1, max_length=50)
    postal_code: str = Field(..., min_length=1, max_length=20)
    phone: Optional[str] = None
    website: Optional[str] = None
    email: Optional[str] = None
    description: Optional[str] = None
    rating: Optional[float] = Field(None, ge=0, le=5)

class ServiceCreate(ServiceBase):
    """Schema for creating a service"""
    google_place_id: Optional[str] = None

class ServiceUpdate(BaseModel):
    """Schema for updating a service"""
    name: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None
    email: Optional[str] = None
    description: Optional[str] = None
    rating: Optional[float] = None

class Service(ServiceBase):
    """Full service schema"""
    id: int
    review_count: int
    is_active: bool
    google_place_id: Optional[str]
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    distance: Optional[float] = None
    
    class Config:
        from_attributes = True

class SearchRequest(BaseModel):
    """Schema for location search request"""
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    service_type: str = Field(..., min_length=1)
    radius_km: Optional[float] = Field(5.0, ge=0.1, le=50)
    limit: Optional[int] = Field(10, ge=1, le=100)

class SearchResponse(BaseModel):
    """Schema for search response"""
    latitude: float
    longitude: float
    service_type: str
    radius_km: float
    results: List[Service]
    total_results: int
    
    class Config:
        from_attributes = True

class LocationRequest(BaseModel):
    """Schema for location validation"""
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    address: Optional[str] = None

class LocationResponse(BaseModel):
    """Schema for location response"""
    latitude: float
    longitude: float
    address: str
    city: str
    state: str
    country: str

class HealthResponse(BaseModel):
    """Schema for health check response"""
    status: str
    version: str
    environment: str

class ErrorResponse(BaseModel):
    """Schema for error response"""
    detail: str
    error_code: Optional[str] = None
