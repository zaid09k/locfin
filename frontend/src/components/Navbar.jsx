import React from 'react';
import { Link } from 'react-router-dom';
import { FiHome, FiSearch, FiBookmark } from 'react-icons/fi';

const Navbar = () => {
  return (
    <nav className="bg-white shadow-md">
      <div className="container flex justify-between items-center py-4">
        <Link to="/" className="flex items-center gap-2 text-xl font-bold text-blue-600">
          <FiSearch size={24} />
          LocFin
        </Link>

        <div className="flex gap-6">
          <Link to="/" className="flex items-center gap-2 text-gray-700 hover:text-blue-600">
            <FiHome size={20} />
            <span>Home</span>
          </Link>
          <Link to="/search" className="flex items-center gap-2 text-gray-700 hover:text-blue-600">
            <FiSearch size={20} />
            <span>Search</span>
          </Link>
          <Link to="/favorites" className="flex items-center gap-2 text-gray-700 hover:text-blue-600">
            <FiBookmark size={20} />
            <span>Favorites</span>
          </Link>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
