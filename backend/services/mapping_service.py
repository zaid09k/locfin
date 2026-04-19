"""
Mapping service - handles Google Maps API interactions
"""

import logging
from typing import List, Dict, Any
import googlemaps

from config import settings

logger = logging.getLogger(__name__)

class MappingService:
    """Service for mapping operations"""
    
    def __init__(self):
        """Initialize mapping service"""
        self.gmaps = None
        if settings.GOOGLE_MAPS_API_KEY:
            self.gmaps = googlemaps.Client(key=settings.GOOGLE_MAPS_API_KEY)
    
    async def search_places(
        self,
        latitude: float,
        longitude: float,
        place_type: str,
        radius_m: int = 5000
    ) -> List[Dict[str, Any]]:
        """
        Search for places using Google Places API
        """
        if not self.gmaps:
            logger.warning("Google Maps API key not configured. Returning empty results.")
            return []
        
        try:
            location = (latitude, longitude)
            
            # Map service types to Google Places types
            type_mapping = {
                'restaurant': 'restaurant',
                'hospital': 'hospital',
                'atm': 'atm',
                'pharmacy': 'pharmacy',
                'gas_station': 'gas_station',
                'parking': 'parking',
                'hotel': 'lodging'
            }
            
            google_type = type_mapping.get(place_type, place_type)
            
            # Search nearby places
            places_result = self.gmaps.places_nearby(
                location=location,
                radius=radius_m,
                type=google_type
            )
            
            places = places_result.get('results', [])
            
            # Get next pages if available
            while "next_page_token" in places_result:
                try:
                    places_result = self.gmaps.places_nearby(
                        page_token=places_result['next_page_token']
                    )
                    places.extend(places_result.get('results', []))
                except Exception as e:
                    logger.warning(f"Error fetching next page: {str(e)}")
                    break
            
            return places
        
        except Exception as e:
            logger.error(f"Error searching places: {str(e)}")
            return []
    
    async def get_place_details(self, place_id: str) -> Dict[str, Any]:
        """
        Get detailed information about a place
        """
        if not self.gmaps:
            logger.warning("Google Maps API key not configured")
            return {}
        
        try:
            place_details = self.gmaps.place(place_id)
            return place_details.get('result', {})
        
        except Exception as e:
            logger.error(f"Error getting place details: {str(e)}")
            return {}
    
    def get_directions(
        self,
        origin: tuple,
        destination: tuple
    ) -> Dict[str, Any]:
        """
        Get directions between two points
        """
        if not self.gmaps:
            logger.warning("Google Maps API key not configured. Cannot get directions.")
            return {}
        
        try:
            directions = self.gmaps.directions(
                origin=origin,
                destination=destination
            )
            
            if directions:
                return {
                    'distance': directions[0]['legs'][0]['distance'],
                    'duration': directions[0]['legs'][0]['duration'],
                    'steps': directions[0]['legs'][0]['steps']
                }
            
            return {}
        
        except Exception as e:
            logger.error(f"Error getting directions: {str(e)}")
            return {}
