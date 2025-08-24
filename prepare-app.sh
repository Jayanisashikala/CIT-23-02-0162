#!/bin/bash
# prepare-app.sh

echo "Preparing Contact Address Book application..."

# Create Docker network if it doesn't exist
if ! docker network ls | grep -q "contact-network"; then
    echo "Creating Docker network..."
    docker network create contact-network
else
    echo "Docker network already exists."
fi

# Create named volume for PostgreSQL data if it doesn't exist
if ! docker volume ls | grep -q "postgres-data"; then
    echo "Creating PostgreSQL data volume..."
    docker volume create postgres-data
else
    echo "PostgreSQL volume already exists."
fi

# Build Flask application image
echo "Building Flask application image..."
docker build -t flask-contact-app ./app

echo "Application preparation complete!"
echo "Next step: Run './start-app.sh' to start the application"