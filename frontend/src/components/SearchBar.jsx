import React, { useState, useEffect } from 'react';
import { FiMapPin, FiSearch } from 'react-icons/fi';

const SearchBar = ({ onSearch, serviceTypes }) => {
  const [searchMode, setSearchMode] = useState('city');
  const [city, setCity] = useState('Mumbai');
  const [latitude, setLatitude] = useState('');
  const [longitude, setLongitude] = useState('');
  const [serviceType, setServiceType] = useState('restaurant');
  const [radius, setRadius] = useState('5');
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    // Get user's current location
    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition((position) => {
        if (!isNaN(position.coords.latitude) && !isNaN(position.coords.longitude)) {
          setLatitude(position.coords.latitude.toFixed(4));
          setLongitude(position.coords.longitude.toFixed(4));
        }
      }, (error) => {
        console.log('Geolocation error:', error);
      });
    }
  }, []);

  const handleSearch = (e) => {
    e.preventDefault();
    setLoading(true);
    onSearch({
      mode: searchMode,
      city: city,
      latitude: parseFloat(latitude) || 0,
      longitude: parseFloat(longitude) || 0,
      serviceType,
      radiusKm: parseFloat(radius) || 5,
    });
    setLoading(false);
  };

  return (
    <div className="bg-white rounded-lg shadow-md p-6 mb-6">
      <h2 className="text-2xl font-bold mb-4 text-gray-800">Find Services Nearby</h2>
      
      <div className="flex gap-6 mb-4">
        <label className="flex items-center gap-2 cursor-pointer">
          <input
            type="radio"
            name="searchMode"
            value="city"
            checked={searchMode === 'city'}
            onChange={() => setSearchMode('city')}
            className="text-blue-600 focus:ring-blue-500"
          />
          <span className="text-gray-700 font-medium">Search by City</span>
        </label>
        <label className="flex items-center gap-2 cursor-pointer">
          <input
            type="radio"
            name="searchMode"
            value="location"
            checked={searchMode === 'location'}
            onChange={() => setSearchMode('location')}
            className="text-blue-600 focus:ring-blue-500"
          />
          <span className="text-gray-700 font-medium">Search by Radius</span>
        </label>
      </div>

      <form onSubmit={handleSearch} className="grid grid-cols-1 md:grid-cols-5 gap-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            Service Type
          </label>
          <select
            value={serviceType}
            onChange={(e) => setServiceType(e.target.value)}
            className="input w-full border-gray-300 rounded-md shadow-sm"
          >
            {serviceTypes.map((type) => (
              <option key={type} value={type}>
                {type.charAt(0).toUpperCase() + type.slice(1).replace('_', ' ')}
              </option>
            ))}
          </select>
        </div>

        {searchMode === 'city' ? (
          <div className="md:col-span-3">
            <label className="block text-sm font-medium text-gray-700 mb-1">
              City
            </label>
            <input
              type="text"
              value={city}
              onChange={(e) => setCity(e.target.value)}
              className="input w-full border-gray-300 rounded-md shadow-sm"
              placeholder="e.g., Mumbai"
              required={searchMode === 'city'}
            />
          </div>
        ) : (
          <>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Latitude
              </label>
              <input
                type="number"
                step="0.0001"
                value={latitude}
                onChange={(e) => setLatitude(e.target.value)}
                className="input w-full border-gray-300 rounded-md shadow-sm"
                placeholder="e.g., 40.7128"
                required={searchMode === 'location'}
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Longitude
              </label>
              <input
                type="number"
                step="0.0001"
                value={longitude}
                onChange={(e) => setLongitude(e.target.value)}
                className="input w-full border-gray-300 rounded-md shadow-sm"
                placeholder="e.g., -74.0060"
                required={searchMode === 'location'}
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Radius (km)
              </label>
              <input
                type="number"
                min="0.1"
                max="50"
                step="0.1"
                value={radius}
                onChange={(e) => setRadius(parseFloat(e.target.value))}
                className="input w-full border-gray-300 rounded-md shadow-sm"
                required={searchMode === 'location'}
              />
            </div>
          </>
        )}

        <div className="flex items-end">
          <button
            type="submit"
            disabled={loading}
            className="btn btn-primary w-full flex items-center justify-center gap-2 bg-blue-600 hover:bg-blue-700 text-white py-2 px-4 rounded-md shadow-sm"
          >
            <FiSearch size={20} />
            {loading ? 'Searching...' : 'Search'}
          </button>
        </div>
      </form>
    </div>
  );
};

export default SearchBar;
