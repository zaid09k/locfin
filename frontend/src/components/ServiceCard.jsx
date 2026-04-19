import React from 'react';
import { FiPhone, FiGlobe, FiMap } from 'react-icons/fi';
import { FaStar } from 'react-icons/fa';

const ServiceCard = ({ service, onSelect }) => {
  return (
    <div className="card hover:shadow-lg transition-shadow duration-200 cursor-pointer" onClick={() => onSelect(service)}>
      <div className="flex justify-between items-start mb-2">
        <div>
          <h3 className="text-lg font-bold text-gray-800">{service.name}</h3>
          <p className="text-sm text-gray-600">
            {service.service_type.charAt(0).toUpperCase() + service.service_type.slice(1)}
          </p>
        </div>
        {service.rating && (
          <div className="flex items-center gap-1 bg-yellow-50 px-2 py-1 rounded">
            <FaStar size={16} className="text-yellow-400" />
            <span className="font-semibold text-gray-800">{service.rating}</span>
          </div>
        )}
      </div>

      <p className="text-sm text-gray-600 mb-2">{service.address}</p>

      <div className="flex flex-col gap-2 text-sm">
        {service.phone && (
          <div className="flex items-center gap-2 text-gray-700">
            <FiPhone size={16} />
            <a href={`tel:${service.phone}`} className="hover:text-blue-600">
              {service.phone}
            </a>
          </div>
        )}
        {service.website && (
          <div className="flex items-center gap-2 text-gray-700">
            <FiGlobe size={16} />
            <a href={service.website} target="_blank" rel="noopener noreferrer" className="hover:text-blue-600 truncate">
              {service.website}
            </a>
          </div>
        )}
        {service.distance && (
          <div className="flex items-center gap-2 text-gray-700 font-semibold">
            <FiMap size={16} />
            {service.distance.toFixed(2)} km away
          </div>
        )}
      </div>

      {service.description && (
        <p className="text-sm text-gray-600 mt-3">{service.description}</p>
      )}
    </div>
  );
};

export default ServiceCard;
