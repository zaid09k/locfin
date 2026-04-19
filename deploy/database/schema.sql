-- Location-Based Service Finder Database Schema

CREATE DATABASE IF NOT EXISTS locfin;
USE locfin;

-- Services Table
CREATE TABLE IF NOT EXISTS services (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    service_type VARCHAR(50) NOT NULL,
    latitude DECIMAL(10, 8) NOT NULL,
    longitude DECIMAL(11, 8) NOT NULL,
    address VARCHAR(500) NOT NULL,
    city VARCHAR(100) NOT NULL,
    state VARCHAR(50) NOT NULL,
    postal_code VARCHAR(20) NOT NULL,
    phone VARCHAR(20),
    website VARCHAR(500),
    email VARCHAR(255),
    description TEXT,
    rating DECIMAL(2, 1),
    review_count INT DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    google_place_id VARCHAR(255) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_service_type (service_type),
    INDEX idx_city (city),
    INDEX idx_location (latitude, longitude),
    INDEX idx_active (is_active),
    INDEX idx_google_place_id (google_place_id)
);

-- Search History Table
CREATE TABLE IF NOT EXISTS search_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(100),
    latitude DECIMAL(10, 8) NOT NULL,
    longitude DECIMAL(11, 8) NOT NULL,
    search_type VARCHAR(50) NOT NULL,
    radius_km DECIMAL(5, 2) NOT NULL,
    results_count INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    INDEX idx_user_id (user_id),
    INDEX idx_created_at (created_at)
);

-- User Favorites Table
CREATE TABLE IF NOT EXISTS user_favorites (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id VARCHAR(100) NOT NULL,
    service_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    UNIQUE KEY unique_user_service (user_id, service_id),
    FOREIGN KEY (service_id) REFERENCES services(id) ON DELETE CASCADE,
    INDEX idx_user_id (user_id)
);

-- Seed some sample data
INSERT INTO services (name, service_type, latitude, longitude, address, city, state, postal_code, phone, website, description, rating, review_count)
VALUES 
    ('Joe\'s Pizza', 'restaurant', 40.7128, -74.0060, '124 Fulton St', 'New York', 'NY', '10038', '(212) 233-7000', 'https://joespizzanyc.com', 'Classic NYC pizza', 4.5, 1230),
    ('Hospital for Special Surgery', 'hospital', 40.7614, -73.9776, '535 E 70th St', 'New York', 'NY', '10021', '(212) 606-1000', 'https://www.hss.edu', 'Orthopedic specialty hospital', 4.7, 856),
    ('Chase ATM', 'atm', 40.7169, -74.0074, '270 Park Ave', 'New York', 'NY', '10017', NULL, NULL, 'Chase bank ATM', 4.2, 45),
    ('CVS Pharmacy', 'pharmacy', 40.7505, -73.9972, '555 W 42nd St', 'New York', 'NY', '10036', '(212) 262-0373', 'https://www.cvs.com', 'Pharmacy and retail store', 3.8, 320);
