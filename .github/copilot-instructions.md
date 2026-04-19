# Copilot Custom Instructions
This workspace contains the Location-Based Service Finder application - a full-stack web application for finding nearby services using location-based search and Google Maps integration.

## Project Structure
- **backend/**: FastAPI Python application with database models and services
- **frontend/**: React application with Vite build tool
- **deploy/**: Docker, CloudFormation, and database schemas

## Key Technologies
- Backend: FastAPI, SQLAlchemy, MySQL
- Frontend: React 18, Vite, Tailwind CSS
- Cloud: AWS (ECS, RDS, ECR, CloudFront)
- APIs: Google Maps API

## Getting Started
1. Local development: `docker-compose up -d`
2. Backend: http://localhost:8000 (API docs at /docs)
3. Frontend: http://localhost:3000

## Important Files
- Backend main app: `backend/main.py`
- Frontend root: `frontend/src/App.jsx`
- Database schema: `deploy/database/schema.sql`
- Docker setup: `docker-compose.yml`
- AWS deployment: `deploy/cloudformation/template.yaml`
