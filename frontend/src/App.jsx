import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Navbar from './components/Navbar';
import HomePage from './pages/HomePage';
import './index.css';

function App() {
  return (
    <Router>
      <Navbar />
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/search" element={<HomePage />} />
        <Route path="/favorites" element={<div className="container py-8"><h1 className="text-2xl font-bold">Favorites (Coming Soon)</h1></div>} />
      </Routes>
    </Router>
  );
}

export default App;
