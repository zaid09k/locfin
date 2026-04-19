@echo off
REM Setup script for local development (Windows)

setlocal enabledelayedexpansion

echo 🚀 Location-Based Service Finder - Setup Script
echo ================================================

REM Check prerequisites
echo 📋 Checking prerequisites...

where docker >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Docker is not installed. Please install Docker first.
    exit /b 1
)

where docker-compose >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Docker Compose is not installed. Please install Docker Compose first.
    exit /b 1
)

REM Create environment files if they don't exist
echo 📝 Setting up environment files...

if not exist "backend\.env" (
    copy backend\.env.example backend\.env
    echo ✅ Created backend\.env
) else (
    echo ✓ backend\.env already exists
)

if not exist "frontend\.env" (
    copy frontend\.env.example frontend\.env
    echo ✅ Created frontend\.env
) else (
    echo ✓ frontend\.env already exists
)

REM Start services with Docker Compose
echo.
echo 🐳 Starting Docker services...
docker-compose up -d

echo.
echo ⏳ Waiting for services to be ready...
timeout /t 10 /nobreak

REM Check service health
echo.
echo 🏥 Checking service health...

powershell -Command "try { $null = Invoke-WebRequest -Uri 'http://localhost:8000/api/health' -UseBasicParsing; Write-Host '✅ Backend is running and healthy' } catch { Write-Host '⚠️  Backend health check failed' }"

echo.
echo ✨ Setup complete!
echo.
echo 🌐 Access the application:
echo    Frontend: http://localhost:3000
echo    Backend: http://localhost:8000
echo    API Docs: http://localhost:8000/docs
echo.
echo 📝 Environment Variables:
echo    Update backend\.env and frontend\.env with your Google Maps API key
echo.
echo 🛑 To stop services: docker-compose down
echo 📊 To view logs: docker-compose logs -f
