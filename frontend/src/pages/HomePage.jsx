import React, { useState, useEffect } from 'react';
import SearchBar from '../components/SearchBar';
import ServiceCard from '../components/ServiceCard';
import MapComponent from '../components/MapComponent';
import { locationAPI } from '../services/api';
import { config } from '../config';

const HomePage = () => {
  const [services, setServices] = useState([]);
  const [userLocation, setUserLocation] = useState(null);
  const [loading, setLoading] = useState(false);
  const [selectedService, setSelectedService] = useState(null);
  const [searchParams, setSearchParams] = useState(null);

  const serviceTypes = [
    'restaurant',
    'hospital',
    'atm',
    'pharmacy',
    'gas_station',
    'parking',
    'hotel',
    'palace',
    'mall',
    'college',
    'park',
  ];

  useEffect(() => {
    // Get user's current location
    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition((position) => {
        setUserLocation({
          lat: position.coords.latitude,
          lng: position.coords.longitude,
        });
      });
    }
  }, []);

  const handleSearch = async (params) => {
    setLoading(true);
    setSearchParams(params);
    try {
      let response;
      let results = [];
      if (params.mode === 'city') {
        response = await locationAPI.getAllServices(params.serviceType, params.city, 0, 100);
        results = response.data || [];
      } else {
        response = await locationAPI.searchServices(
          params.latitude,
          params.longitude,
          params.serviceType,
          params.radiusKm
        );
        results = response.data.results || [];
      }
      setServices(results);
    } catch (error) {
      console.error('Search error:', error);
      if (!error.response) {
        alert('Network error: Cannot connect to the server. Please ensure the backend is running.');
      } else if (error.response.status === 500) {
        alert('Server error: The backend encountered an error or is unreachable.');
      } else {
        alert('Failed to search services');
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="container py-8">
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-gray-800 mb-2">
            Location-Based Service Finder
          </h1>
          <p className="text-gray-600">
            Find restaurants, hospitals, ATMs, and more nearby
          </p>
        </div>

        <SearchBar onSearch={handleSearch} serviceTypes={serviceTypes} />

        {loading && (
          <div className="text-center py-8">
            <div className="inline-block">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
            </div>
            <p className="mt-4 text-gray-600">Searching for services...</p>
          </div>
        )}

        {services.length > 0 && (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
            {/* Map */}
            <div className="lg:col-span-2">
              <div className="bg-white rounded-lg shadow-md overflow-hidden">
                <MapComponent
                  services={services}
                  userLocation={userLocation}
                  apiKey={config.GOOGLE_MAPS_API_KEY}
                />
              </div>
            </div>

            {/* Service List */}
            <div className="bg-white rounded-lg shadow-md p-4">
              <h2 className="text-xl font-bold text-gray-800 mb-4">
                {services.length} Results Found
              </h2>
              <div className="space-y-4 max-h-96 overflow-y-auto">
                {services.map((service) => (
                  <ServiceCard
                    key={service.id}
                    service={service}
                    onSelect={setSelectedService}
                  />
                ))}
              </div>
            </div>
          </div>
        )}

        {!loading && services.length === 0 && searchParams && (
          <div className="text-center py-12">
            <p className="text-gray-600 text-lg">
              No services found for {searchParams.serviceType} within {searchParams.radiusKm} km
            </p>
          </div>
        )}

        {!loading && services.length === 0 && !searchParams && (
          <div className="text-center py-12">
            <p className="text-gray-600 text-lg">
              Enter your location and select a service type to get started
            </p>
          </div>
        )}
      </div>
    </div>
  );
};

export default HomePage;
