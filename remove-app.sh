#!/bin/bash
# remove-app.sh

echo "Removing Contact Address Book application and all resources..."

# Stop and remove containers
echo "Stopping and removing containers..."
docker stop flask-app postgres-db 2>/dev/null || true
docker rm flask-app postgres-db 2>/dev/null || true

# Remove custom Docker image
echo "Removing Flask application image..."
docker rmi flask-contact-app 2>/dev/null || true

# Remove Docker network
echo "Removing Docker network..."
docker network rm contact-network 2>/dev/null || true

# Remove named volumes (this will delete all data)
echo "Removing persistent volumes..."
docker volume rm postgres-data 2>/dev/null || true

# Clean up any dangling images
echo "Cleaning up dangling images..."
docker image prune -f 2>/dev/null || true

echo ""
echo "✅ All application resources have been removed!"
echo ""
echo "⚠️  WARNING: All contact data has been permanently deleted."
echo "To recreate the application: ./prepare-app.sh"