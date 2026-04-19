#!/bin/bash
# Cleanup script to remove all Docker containers and volumes

set -e

echo "🧹 Cleaning up Docker resources..."

# Stop all containers
echo "Stopping containers..."
docker-compose down

# Remove containers
echo "Removing containers..."
docker container prune -f

# Remove unused images
echo "Removing unused images..."
docker image prune -f

# Remove unused volumes
echo "Removing unused volumes..."
docker volume prune -f

echo "✨ Cleanup complete!"
