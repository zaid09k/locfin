"""
Location service - handles location-based operations
"""

import logging
from math import radians, cos, sin, asin, sqrt
from typing import List
from sqlalchemy.orm import Session
from sqlalchemy import and_
import googlemaps

from models import Service
from config import settings

logger = logging.getLogger(__name__)

class LocationService:
    """Service for location-based operations"""
    
    def __init__(self):
        """Initialize location service"""
        self.gmaps = None
        if settings.GOOGLE_MAPS_API_KEY:
            self.gmaps = googlemaps.Client(key=settings.GOOGLE_MAPS_API_KEY)
    
    def find_nearby_services(
        self,
        latitude: float,
        longitude: float,
        service_type: str,
        radius_km: float = 5.0,
        limit: int = 10,
        db: Session = None
    ) -> List[Service]:
        """Find services nearby given coordinates"""
        if not db:
            return []
        
        try:
            logger.info(f"Searching for {service_type} near {latitude}, {longitude} within {radius_km}km")
            
            # Convert radius to approximate degrees (rough approximation)
            radius_degrees = radius_km / 111.0
            
            # Query services within bounding box
            services = db.query(Service).filter(
                Service.is_active == True,
                Service.service_type == service_type,
                Service.latitude >= latitude - radius_degrees,
                Service.latitude <= latitude + radius_degrees,
                Service.longitude >= longitude - radius_degrees,
                Service.longitude <= longitude + radius_degrees
            ).limit(limit * 2).all()  # Get more for filtering
            
            logger.info(f"Bounding box query returned {len(services)} services")
            
            # Filter by exact distance
            filtered_services = []
            for service in services:
                distance = self.calculate_distance(
                    lat1=latitude,
                    lon1=longitude,
                    lat2=service.latitude,
                    lon2=service.longitude
                )
                
                if distance <= radius_km:
                    service.distance = distance
                    filtered_services.append(service)
                    logger.info(f"  Included: {service.name} at {distance:.2f}km")
            
            # Sort by distance
            filtered_services.sort(key=lambda x: x.distance)
            
            logger.info(f"Final result: {len(filtered_services)} services")
            return filtered_services[:limit]
        
        except Exception as e:
            logger.error(f"Error finding nearby services: {str(e)}")
            return []
    
    @staticmethod
    def calculate_distance(
        lat1: float,
        lon1: float,
        lat2: float,
        lon2: float
    ) -> float:
        """
        Calculate the great circle distance between two points 
        on the earth (specified in decimal degrees)
        Returns distance in kilometers
        """
        try:
            # Convert decimal degrees to radians
            lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])
            
            # Haversine formula
            dlon = lon2 - lon1
            dlat = lat2 - lat1
            a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
            c = 2 * asin(sqrt(a))
            r = 6371  # Radius of earth in kilometers
            
            return c * r
        
        except Exception as e:
            logger.error(f"Error calculating distance: {str(e)}")
            return 0.0
    
    @staticmethod
    def validate_coordinates(latitude: float, longitude: float) -> bool:
        """Validate latitude and longitude coordinates"""
        try:
            return -90 <= latitude <= 90 and -180 <= longitude <= 180
        except Exception as e:
            logger.error(f"Error validating coordinates: {str(e)}")
            return False
    
    async def reverse_geocode(
        self,
        latitude: float,
        longitude: float
    ) -> dict:
        """
        Reverse geocode coordinates to address
        """
        if not self.gmaps:
            logger.warning("Google Maps API key not configured")
            return {
                'address': f"{latitude}, {longitude}",
                'city': '',
                'state': '',
                'country': ''
            }
        
        try:
            result = self.gmaps.reverse_geocode((latitude, longitude))
            
            if result:
                address_components = result[0]['address_components']
                
                location_info = {
                    'address': result[0].get('formatted_address', ''),
                    'city': '',
                    'state': '',
                    'country': ''
                }
                
                # Extract city, state, country from components
                for component in address_components:
                    if 'locality' in component['types']:
                        location_info['city'] = component['long_name']
                    if 'administrative_area_level_1' in component['types']:
                        location_info['state'] = component['long_name']
                    if 'country' in component['types']:
                        location_info['country'] = component['long_name']
                
                return location_info
            
            return {}
        
        except Exception as e:
            logger.error(f"Error reverse geocoding: {str(e)}")
            return {}
