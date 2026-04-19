#!/bin/bash
# Database backup script

set -e

BACKUP_DIR="./backups"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
BACKUP_FILE="$BACKUP_DIR/backup_$TIMESTAMP.sql"

# Create backup directory if it doesn't exist
mkdir -p $BACKUP_DIR

echo "📦 Backing up database..."

# Backup database from Docker container
docker-compose exec -T mysql mysqldump -u root -ppassword locfin > $BACKUP_FILE

echo "✅ Backup saved to: $BACKUP_FILE"

# Show backup info
ls -lh $BACKUP_FILE
