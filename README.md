# Contact Address Book - Flask Docker Application

A containerized web application for managing personal contacts with persistent data storage.

## Application Description

This Contact Address Book application allows users to:
- **Add new contacts** with comprehensive information (name, email, phone, address)
- **View all contacts** in a clean, responsive card-based interface
- **Edit existing contacts** with pre-populated form data
- **Delete contacts** with confirmation prompts
- **Search contacts** by name, email, or phone number
- **Persistent data storage** that survives container restarts

The application features a modern, mobile-responsive design using Bootstrap 5 with intuitive navigation and user-friendly forms.

## Deployment Requirements

### Software Requirements
- **Docker Engine**: Version 20.10 or later
- **Docker Compose**: Version 2.0 or later (optional, for docker-compose.yaml usage)
- **Operating System**: Linux, macOS, or Windows with WSL2
- **Available Ports**: Port 5000 must be available on the host system
- **Memory**: Minimum 512MB RAM available for containers
- **Storage**: At least 1GB free disk space

### System Prerequisites
```bash
# Verify Docker installation
docker --version
docker-compose --version

# Ensure Docker service is running
sudo systemctl status docker  # Linux
# or check Docker Desktop is running on macOS/Windows
```

## Network and Volume Details

### Docker Networks
- **Network Name**: `contact-network`
- **Network Type**: Bridge network for inter-container communication
- **Purpose**: Enables Flask app to communicate with PostgreSQL database using container names

### Named Volumes
- **Volume Name**: `postgres-data`
- **Mount Point**: `/var/lib/postgresql/data` (inside PostgreSQL container)
- **Purpose**: Persistent storage for all contact data and database files
- **Data Persistence**: Survives container stops, restarts, and recreations

## Container Configuration

### Flask Application Container
- **Container Name**: `flask-app`
- **Base Image**: `python:3.9-slim`
- **Exposed Port**: `5000:5000` (host:container)
- **Restart Policy**: `unless-stopped`
- **Environment Variables**:
  - `DB_HOST=postgres-db`
  - `DB_NAME=contacts`
  - `DB_USER=postgres`
  - `DB_PASS=password`
- **Dependencies**: Python Flask, psycopg2-binary, Werkzeug

### PostgreSQL Database Container
- **Container Name**: `postgres-db`
- **Base Image**: `postgres:13`
- **Internal Port**: `5432` (not exposed to host)
- **Restart Policy**: `unless-stopped`
- **Environment Variables**:
  - `POSTGRES_DB=contacts`
  - `POSTGRES_USER=postgres`
  - `POSTGRES_PASSWORD=password`
- **Data Volume**: Mounted persistent volume for data storage

## Container List and Roles

| Container Name | Role | Base Image | Ports | Purpose |
|----------------|------|------------|-------|---------|
| `flask-app` | Web Application | `python:3.9-slim` | `5000:5000` | Serves web interface, handles HTTP requests, manages contact operations |
| `postgres-db` | Database Server | `postgres:13` | `5432` (internal) | Stores contact data persistently, provides SQL database services |

## Instructions

### 1. Prepare the Application
Creates Docker images, networks, and volumes:
```bash
chmod +x *.sh
./prepare-app.sh
```
**Output:**
```
Preparing Contact Address Book application...
Creating Docker network...
Creating PostgreSQL data volume...
Building Flask application image...
Application preparation complete!
```

### 2. Start the Application
Launches all containers with proper configuration:
```bash
./start-app.sh
```
**Output:**
```
Starting Contact Address Book application...
Starting PostgreSQL database...
Waiting for PostgreSQL to be ready...
Starting Flask application...
✅ Application started successfully!
🌐 The Contact Address Book is available at: http://localhost:5000
```

### 3. Access the Application
Open your web browser and navigate to: **http://localhost:5000**

#### Application Features:
- **Home Page**: View all contacts in card format
- **Add Contact**: Form to create new contacts
- **Edit Contact**: Modify existing contact information
- **Search**: Find contacts by name, email, or phone
- **Delete**: Remove contacts with confirmation

### 4. Stop the Application
Stops all containers while preserving data:
```bash
./stop-app.sh
```
**Output:**
```
Stopping Contact Address Book application...
Stopping Flask application...
Stopping PostgreSQL database...
✅ Application stopped successfully!
📝 Note: All data is preserved in persistent volumes.
```

### 5. Remove All Resources
Completely removes application and all data:
```bash
./remove-app.sh
```
**Output:**
```
Removing Contact Address Book application and all resources...
✅ All application resources have been removed!
⚠️ WARNING: All contact data has been permanently deleted.
```

## Example Workflow

```bash
# Step 1: Create application resources
./prepare-app.sh
Preparing Contact Address Book application...
Creating Docker network...
Creating PostgreSQL data volume...
Building Flask application image...
Application preparation complete!

# Step 2: Run the application
./start-app.sh
Starting Contact Address Book application...
Starting PostgreSQL database...
Waiting for PostgreSQL to be ready...
Starting Flask application...
✅ Application started successfully!
🌐 The Contact Address Book is available at: http://localhost:5000

# Step 3: Open web browser and interact with the application
# Navigate to http://localhost:5000
# Add contacts, search, edit, delete as needed

# Step 4: Pause the application (data preserved)
./stop-app.sh
Stopping Contact Address Book application...
✅ Application stopped successfully!
📝 Note: All data is preserved in persistent volumes.

# Step 5: Delete all application resources (optional)
./remove-app.sh
Removing Contact Address Book application and all resources...
✅ All application resources have been removed!
⚠️ WARNING: All contact data has been permanently deleted.
```

## Docker Compose Usage (Alternative)

If you prefer using Docker Compose:

```bash
# Build and start services
docker-compose up -d --build

# Stop services (data preserved)
docker-compose stop

# Remove everything including volumes
docker-compose down -v
```

## Troubleshooting

### Common Issues and Solutions

**Port 5000 already in use:**
```bash
# Check what's using port 5000
lsof -i :5000
# Kill the process or change port in start-app.sh
```

**Database connection errors:**
```bash
# Check container logs
docker logs postgres-db
docker logs flask-app

# Ensure containers are on the same network
docker network inspect contact-network
```

**Permission denied on scripts:**
```bash
chmod +x *.sh
```

**Application not starting:**
```bash
# Verify Docker is running
docker ps

# Check container status
docker logs flask-app
```

## File Structure

```
contact-address-book/
├── app/
│   ├── __init__.py
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── templates/
│       ├── base.html
│       ├── index.html
│       ├── add_contact.html
│       ├── edit_contact.html
│       └── search.html
├── prepare-app.sh
├── start-app.sh
├── stop-app.sh
├── remove-app.sh
├── docker-compose.yaml (optional)
└── README.md
```

## Technology Stack

- **Backend**: Python Flask 2.3.3
- **Database**: PostgreSQL 13
- **Frontend**: HTML5, Bootstrap 5, Font Awesome
- **Containerization**: Docker & Docker Compose
- **Database Driver**: psycopg2-binary

## Security Notes

- Database credentials are configured for development use
- In production, use environment variables or Docker secrets
- Consider implementing HTTPS and authentication
- Regularly update base images for security patches

## License

This project is created for educational purposes as part of CCS3308 - Virtualization and Containers coursework.