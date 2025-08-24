#!/bin/bash
# stop-app.sh

echo "Stopping Contact Address Book application..."

# Stop Flask application container
if docker ps | grep -q "flask-app"; then
    echo "Stopping Flask application..."
    docker stop flask-app
else
    echo "Flask application is not running."
fi

# Stop PostgreSQL container
if docker ps | grep -q "postgres-db"; then
    echo "Stopping PostgreSQL database..."
    docker stop postgres-db
else
    echo "PostgreSQL database is not running."
fi

echo ""
echo "✅ Application stopped successfully!"
echo ""
echo "📝 Note: All data is preserved in persistent volumes."
echo "To restart: ./start-app.sh"
echo "To completely remove all data: ./remove-app.sh"