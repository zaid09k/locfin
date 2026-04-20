# Location-Based Service Finder

A cloud-based web application that helps users find nearby services such as restaurants, hospitals, ATMs, pharmacies, and more. This project demonstrates modern cloud computing, location-based services, and full-stack development with scalable architecture.

## Features

- **Location-Based Search**: Find services nearby using your current location
- **Multiple Service Types**: Search for restaurants, hospitals, ATMs, pharmacies, gas stations, parking, and hotels
- **Interactive Map**: Visualize services on an interactive Google Map
- **Distance Calculation**: Calculate distances between your location and services
- **Service Details**: View comprehensive information about each service
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile devices
- **Scalable Architecture**: Built with cloud-native technologies for high availability

## Tech Stack

### Backend
- **Framework**: FastAPI (Python)
- **Database**: MySQL
- **API**: RESTful API with Swagger/OpenAPI documentation
- **Mapping**: Google Maps API integration
- **Deployment**: Docker, AWS ECS

### Frontend
- **Framework**: React 18
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **Mapping**: Google Maps React component
- **State Management**: React Hooks
- **HTTP Client**: Axios

### Cloud & DevOps
- **Containerization**: Docker
- **Orchestration**: Docker Compose (development), AWS ECS (production)
- **Infrastructure as Code**: AWS CloudFormation
- **Database**: AWS RDS MySQL
- **CDN**: AWS CloudFront
- **Registry**: AWS ECR
- **CI/CD**: GitHub Actions (ready for implementation)

## Project Structure

```
locfin/
├── backend/                 # FastAPI backend application
│   ├── routes/             # API route handlers
│   ├── services/           # Business logic (location, mapping)
│   ├── models.py           # SQLAlchemy ORM models
│   ├── schemas.py          # Pydantic validation schemas
│   ├── database.py         # Database configuration
│   ├── config.py           # Application settings
│   ├── main.py             # Application entry point
│   └── requirements.txt     # Python dependencies
├── frontend/               # React frontend application
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── pages/         # Page components
│   │   ├── services/      # API service layer
│   │   ├── App.jsx        # Root component
│   │   └── main.jsx       # Entry point
│   ├── public/            # Static files
│   ├── package.json       # Node dependencies
│   └── vite.config.js     # Vite configuration
├── deploy/
│   ├── database/          # Database schema
│   ├── docker/            # Dockerfiles
│   ├── cloudformation/    # AWS infrastructure
│   └── scripts/           # Deployment scripts
├── docker-compose.yml     # Local development compose
└── README.md              # This file
```

## Prerequisites

- **Local Development**:
  - Docker and Docker Compose
  - Node.js 18+
  - Python 3.11+
  - MySQL 8.0+

- **AWS Deployment**:
  - AWS Account
  - AWS CLI configured
  - Google Maps API Key
  - Docker Hub account (or AWS ECR)

## Getting Started

### Local Development with Docker Compose

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd locfin
   ```

2. **Configure environment variables**:
   ```bash
   cp backend/.env.example backend/.env
   cp frontend/.env.example frontend/.env
   ```

3. **Update environment variables**:
   - Add your Google Maps API key to both `.env` files
   - Adjust database credentials if needed

4. **Start the application**:
   ```bash
   docker-compose up -d
   ```

5. **Access the application**:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

### Manual Local Development

#### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

5. **Run the application**:
   ```bash
   uvicorn main:app --reload
   ```

#### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

4. **Run the development server**:
   ```bash
   npm run dev
   ```

5. **Build for production**:
   ```bash
   npm run build
   ```

## API Documentation

The API documentation is available at `http://localhost:8000/docs` (Swagger UI) or `http://localhost:8000/redoc` (ReDoc).

### Key Endpoints

#### Health Check
- `GET /api/health` - Health check endpoint
- `GET /api/ready` - Readiness check (Kubernetes)

#### Services
- `GET /api/services/` - Get all services with optional filters
- `GET /api/services/{id}` - Get specific service
- `POST /api/services/search` - Search for nearby services
- `POST /api/services/search-places` - Search using Google Places API
- `POST /api/services/` - Create new service (admin)
- `PUT /api/services/{id}` - Update service (admin)
- `DELETE /api/services/{id}` - Delete service (admin)

#### Locations
- `POST /api/locations/geocode` - Convert coordinates to address
- `POST /api/locations/validate` - Validate coordinates
- `POST /api/locations/distance` - Calculate distance between points

## Database Schema

### Services Table
- `id`: Primary key
- `name`: Service name
- `service_type`: Type of service (restaurant, hospital, etc.)
- `latitude`, `longitude`: Coordinates
- `address`, `city`, `state`, `postal_code`: Location details
- `phone`, `website`, `email`: Contact information
- `description`: Service description
- `rating`, `review_count`: Google rating information
- `google_place_id`: Reference to Google Places
- `is_active`: Soft delete flag

### Search History Table
- Tracks user searches for analytics

### User Favorites Table
- Stores user's favorite services

## AWS Deployment

### Prerequisites
1. AWS Account with appropriate permissions
2. Docker images built and pushed to ECR
3. Google Maps API key

### Deploy Using CloudFormation

1. **Create database credentials secret**:
   ```bash
   aws secretsmanager create-secret \
     --name LocationFinDBPassword \
     --secret-string '{"password":"your-secure-password"}'
   ```

2. **Deploy the CloudFormation stack**:
   ```bash
   aws cloudformation create-stack \
     --stack-name location-fin-stack \
     --template-body file://deploy/cloudformation/template.yaml \
     --parameters \
       ParameterKey=GoogleMapsApiKey,ParameterValue=your-api-key \
       ParameterKey=Environment,ParameterValue=production
   ```

3. **Monitor stack creation**:
   ```bash
   aws cloudformation describe-stacks \
     --stack-name location-fin-stack \
     --query 'Stacks[0].StackStatus'
   ```

### Build and Push Docker Images

1. **Build backend image**:
   ```bash
   docker build -f deploy/docker/Dockerfile.backend -t location-fin-backend:latest .
   aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com
   docker tag location-fin-backend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/location-fin-backend:latest
   docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/location-fin-backend:latest
   ```

2. **Build frontend image**:
   ```bash
   docker build -f deploy/docker/Dockerfile.frontend -t location-fin-frontend:latest .
   docker tag location-fin-frontend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/location-fin-frontend:latest
   docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/location-fin-frontend:latest
   ```

## Environment Variables

### Backend (.env)
```
ENVIRONMENT=development
DEBUG=True
DATABASE_URL=mysql+pymysql://root:password@localhost:3306/locfin
GOOGLE_MAPS_API_KEY=your_api_key
AWS_REGION=us-east-1
PORT=8000
HOST=0.0.0.0
FRONTEND_URL=http://localhost:3000
```

### Frontend (.env)
```
REACT_APP_API_URL=http://localhost:8000/api
REACT_APP_GOOGLE_MAPS_API_KEY=your_api_key
```

## Performance Optimization

- Database indexes on frequently searched columns (service_type, city, coordinates)
- Connection pooling for database queries
- Haversine formula for efficient distance calculations
- CloudFront CDN for static assets
- Response compression in FastAPI
- React component code splitting with Vite

## Security Considerations

- Environment variables for sensitive data
- SQL injection prevention through ORM
- CORS configuration
- Input validation with Pydantic schemas
- RDS encryption enabled
- S3 bucket public access blocked

## Scaling Considerations

- Horizontal scaling with ECS Auto Scaling
- Database replication with RDS Multi-AZ
- Read replicas for reporting queries
- Caching layer (Redis) for frequently accessed services
- API rate limiting and throttling
- Service mesh for microservices (future)

## Monitoring and Logging

- CloudWatch logs for ECS tasks
- Application logs to stdout/stderr
- Health check endpoints for monitoring
- Metrics collection ready for CloudWatch

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit changes
4. Push to branch
5. Create Pull Request

## Troubleshooting

### Docker Compose Issues
- Ensure Docker daemon is running
- Check port availability (3000, 8000, 3306)
- Review logs: `docker-compose logs -f`

### Database Connection Issues
- Verify MySQL is running and accessible
- Check DATABASE_URL configuration
- Ensure database exists: `SHOW DATABASES;`

### API Connection Issues
- Verify backend is running on port 8000
- Check CORS configuration
- Review browser console for errors

### Map Not Loading
- Verify Google Maps API key is valid
- Check API key restrictions and enabled APIs
- Ensure billing is enabled in Google Cloud

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Support

For support, please open an issue on the GitHub repository or contact the development team.

