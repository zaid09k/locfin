# Quick Start Guide

## 🚀 Start Development in 2 Minutes

### Prerequisites
- Docker and Docker Compose installed
- Google Maps API key

### Option 1: Using Setup Script (Easiest)

#### On Linux/Mac:
```bash
chmod +x setup.sh
./setup.sh
```

#### On Windows:
```bash
setup.bat
```

### Option 2: Manual Setup

1. **Clone and Navigate:**
   ```bash
   cd locfin
   ```

2. **Create Environment Files:**
   ```bash
   cp backend/.env.example backend/.env
   cp frontend/.env.example frontend/.env
   ```

3. **Add Google Maps API Key:**
   - Edit both `.env` files
   - Add your Google Maps API key

4. **Start Services:**
   ```bash
   docker-compose up -d
   ```

### 🌐 Access Application

- **Frontend:** http://localhost:3000
- **Backend:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

### 📱 Test the Application

1. Allow location access in browser
2. Select a service type (e.g., Restaurant)
3. Adjust search radius
4. Click "Search"
5. View results on the map

### 🛑 Stop Services

```bash
docker-compose down
```

### 📝 Common Commands

```bash
# View logs
docker-compose logs -f

# Rebuild images
docker-compose build

# Access backend shell
docker-compose exec backend bash

# Access MySQL
docker-compose exec mysql mysql -u root -ppassword locfin

# Remove all data
docker-compose down -v
```

## 🔧 For Development

### Backend Development

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run with hot reload
uvicorn main:app --reload
```

### Frontend Development

```bash
cd frontend

# Install dependencies
npm install

# Run dev server
npm run dev

# Build for production
npm run build
```

## 🚀 Deployment to AWS

See [AWS Deployment Guide](./deploy/AWS_DEPLOYMENT_GUIDE.md)

```bash
./deploy/scripts/deploy-aws.sh
```

## 📚 Additional Resources

- [Full README](./README.md)
- [AWS Deployment Guide](./deploy/AWS_DEPLOYMENT_GUIDE.md)
- [API Documentation](http://localhost:8000/docs)
- [GitHub Repository](https://github.com/yourusername/locfin)

## 🆘 Troubleshooting

### Port Already in Use
```bash
# Change ports in docker-compose.yml
# Or kill process using the port
lsof -i :3000  # Find process on port 3000
kill -9 <PID>
```

### Database Connection Error
```bash
# Check if MySQL is running
docker-compose logs mysql

# Reset database
docker-compose down -v
docker-compose up -d
```

### API Not Responding
```bash
# Check backend logs
docker-compose logs backend

# Rebuild container
docker-compose down
docker-compose build
docker-compose up -d
```

### Google Maps Not Loading
- Check API key in `.env` file
- Verify API is enabled in Google Cloud Console
- Check browser console for errors

## 📞 Support

For issues or questions, please open an issue on GitHub or check the documentation.
