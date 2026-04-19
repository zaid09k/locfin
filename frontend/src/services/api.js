import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || '/api';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const locationAPI = {
  searchServices: (latitude, longitude, serviceType, radiusKm = 5, limit = 10) =>
    apiClient.post('/services/search', {
      latitude,
      longitude,
      service_type: serviceType,
      radius_km: radiusKm,
      limit,
    }),

  searchPlaces: (latitude, longitude, serviceType, radiusKm = 5, limit = 10) =>
    apiClient.post('/services/search-places', {
      latitude,
      longitude,
      service_type: serviceType,
      radius_km: radiusKm,
      limit,
    }),

  getService: (serviceId) =>
    apiClient.get(`/services/${serviceId}`),

  getAllServices: (serviceType = null, city = null, skip = 0, limit = 10) =>
    apiClient.get('/services/', {
      params: { service_type: serviceType, city, skip, limit },
    }),

  createService: (serviceData) =>
    apiClient.post('/services/', serviceData),

  updateService: (serviceId, serviceData) =>
    apiClient.put(`/services/${serviceId}`, serviceData),

  deleteService: (serviceId) =>
    apiClient.delete(`/services/${serviceId}`),

  geocodeLocation: (latitude, longitude, address = null) =>
    apiClient.post('/locations/geocode', {
      latitude,
      longitude,
      address,
    }),

  validateLocation: (latitude, longitude) =>
    apiClient.post('/locations/validate', {
      latitude,
      longitude,
    }),

  calculateDistance: (lat1, lon1, lat2, lon2) =>
    apiClient.post('/locations/distance', {}, {
      params: { lat1, lon1, lat2, lon2 },
    }),

  healthCheck: () =>
    apiClient.get('/health'),
};

export default apiClient;
