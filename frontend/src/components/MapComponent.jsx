import React, { useState, useEffect } from 'react';
import { GoogleMap, LoadScript, MarkerF, InfoWindowF } from '@react-google-maps/api';
import { FiX } from 'react-icons/fi';

const MapComponent = ({ services, userLocation, apiKey }) => {
  const [selectedService, setSelectedService] = useState(null);
  const [mapCenter, setMapCenter] = useState(userLocation || { lat: 40.7128, lng: -74.006 });

  useEffect(() => {
    if (userLocation) {
      setMapCenter(userLocation);
    }
  }, [userLocation]);

  const mapStyles = {
    height: '500px',
    width: '100%',
  };

  const defaultCenter = {
    lat: 40.7128,
    lng: -74.006,
  };

  if (!apiKey) {
    return (
      <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4 text-center">
        <p className="text-yellow-800">
          Google Maps API key not configured. Please add REACT_APP_GOOGLE_MAPS_API_KEY to your environment variables.
        </p>
      </div>
    );
  }

  return (
    <LoadScript googleMapsApiKey={apiKey}>
      <GoogleMap mapContainerStyle={mapStyles} center={mapCenter} zoom={14}>
        {/* User Location Marker */}
        {userLocation && (
          <MarkerF
            position={userLocation}
            title="Your Location"
            icon={{
              path: 'M0 0 C-2 -5 -10 -20 -10 -30 C-10 -40 -5 -50 0 -50 C5 -50 10 -40 10 -30 C10 -20 2 -5 0 0 Z',
              fillColor: '#4285F4',
              fillOpacity: 1,
              strokeColor: '#ffffff',
              strokeWeight: 2,
              scale: 1,
            }}
          />
        )}

        {/* Service Markers */}
        {services.map((service) => (
          <MarkerF
            key={service.id}
            position={{
              lat: service.latitude,
              lng: service.longitude,
            }}
            title={service.name}
            onClick={() => setSelectedService(service)}
            icon={{
              url: 'http://maps.google.com/mapfiles/ms/icons/red-dot.png',
            }}
          />
        ))}

        {/* Info Window */}
        {selectedService && (
          <InfoWindowF
            position={{
              lat: selectedService.latitude,
              lng: selectedService.longitude,
            }}
            onCloseClick={() => setSelectedService(null)}
          >
            <div className="bg-white p-3 rounded max-w-xs">
              <div className="flex justify-between items-start mb-2">
                <div>
                  <h3 className="font-bold text-gray-800">{selectedService.name}</h3>
                  <p className="text-sm text-gray-600">{selectedService.service_type}</p>
                </div>
                <button onClick={() => setSelectedService(null)}>
                  <FiX size={16} />
                </button>
              </div>
              <p className="text-xs text-gray-600">{selectedService.address}</p>
              {selectedService.phone && (
                <p className="text-xs text-gray-600">Phone: {selectedService.phone}</p>
              )}
              {selectedService.rating && (
                <p className="text-xs text-gray-600">Rating: {selectedService.rating}⭐</p>
              )}
            </div>
          </InfoWindowF>
        )}
      </GoogleMap>
    </LoadScript>
  );
};

export default MapComponent;
