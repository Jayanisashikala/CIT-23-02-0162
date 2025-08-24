#!/bin/bash
# start-app.sh

echo "Starting Contact Address Book application..."

# Start PostgreSQL container
echo "Starting PostgreSQL database..."
docker run -d \
    --name postgres-db \
    --network contact-network \
    --restart unless-stopped \
    -e POSTGRES_DB=contacts \
    -e POSTGRES_USER=postgres \
    -e POSTGRES_PASSWORD=password \
    -v postgres-data:/var/lib/postgresql/data \
    postgres:13

# Wait for PostgreSQL to be ready
echo "Waiting for PostgreSQL to be ready..."
sleep 10

# Start Flask application container
echo "Starting Flask application..."
docker run -d \
    --name flask-app \
    --network contact-network \
    --restart unless-stopped \
    -p 5000:5000 \
    -e DB_HOST=postgres-db \
    -e DB_NAME=contacts \
    -e DB_USER=postgres \
    -e DB_PASS=password \
    flask-contact-app

# Wait for application to start
echo "Waiting for application to start..."
sleep 5

# Check if containers are running
if docker ps | grep -q "postgres-db" && docker ps | grep -q "flask-app"; then
    echo ""
    echo "✅ Application started successfully!"
    echo ""
    echo "🌐 The Contact Address Book is available at: http://localhost:5000"
    echo ""
    echo "📋 Available actions:"
    echo "   • Add new contacts"
    echo "   • Edit existing contacts"
    echo "   • Delete contacts"
    echo "   • Search contacts"
    echo ""
    echo "To stop the application: ./stop-app.sh"
    echo "To remove all resources: ./remove-app.sh"
else
    echo "❌ Failed to start application. Check container logs:"
    echo "   docker logs postgres-db"
    echo "   docker logs flask-app"
fi
