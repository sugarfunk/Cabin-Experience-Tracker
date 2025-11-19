# Setup Guide

Complete guide to setting up the Mountain Cabin Review System.

## Table of Contents
1. [System Requirements](#system-requirements)
2. [Docker Installation](#docker-installation)
3. [Configuration](#configuration)
4. [Running the Application](#running-the-application)
5. [Troubleshooting](#troubleshooting)
6. [Production Deployment](#production-deployment)

## System Requirements

### Minimum Requirements
- **OS**: Linux, macOS, or Windows 10/11
- **RAM**: 4GB minimum, 8GB recommended
- **Disk**: 10GB free space
- **Docker**: Version 24.0 or higher
- **Docker Compose**: Version 2.0 or higher

### For Local Development (Optional)
- **Python**: 3.11 or higher
- **Node.js**: 20.0 or higher
- **npm**: 10.0 or higher

## Docker Installation

### Linux
```bash
# Update package index
sudo apt-get update

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Add your user to docker group
sudo usermod -aG docker $USER

# Install Docker Compose
sudo apt-get install docker-compose-plugin

# Verify installation
docker --version
docker compose version
```

### macOS
1. Download Docker Desktop for Mac from https://www.docker.com/products/docker-desktop
2. Install and start Docker Desktop
3. Verify: `docker --version && docker compose version`

### Windows
1. Install WSL2: https://docs.microsoft.com/en-us/windows/wsl/install
2. Download Docker Desktop for Windows from https://www.docker.com/products/docker-desktop
3. Install and start Docker Desktop
4. Verify: `docker --version && docker compose version`

## Configuration

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/Cabin-Experience-Tracker.git
cd Cabin-Experience-Tracker
```

### 2. Create Environment File

```bash
cp .env.example .env
```

### 3. Configure Environment Variables

Edit `.env` with your preferred editor:

```bash
nano .env  # or vim, code, etc.
```

#### Essential Configuration

**Database** (Keep defaults for Docker):
```bash
DATABASE_URL=postgresql://cabin_user:cabin_password@postgres:5432/cabin_tracker
POSTGRES_USER=cabin_user
POSTGRES_PASSWORD=cabin_password  # Change in production!
POSTGRES_DB=cabin_tracker
```

**Security** (IMPORTANT - Change these!):
```bash
SECRET_KEY=generate-a-long-random-string-here
ADMIN_EMAIL=your-email@example.com
ADMIN_PASSWORD=change-this-password
```

Generate a secure secret key:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

**MinIO/Image Storage**:
```bash
MINIO_ACCESS_KEY=minio_access_key  # Change in production
MINIO_SECRET_KEY=minio_secret_key  # Change in production
MINIO_BUCKET_NAME=cabin-photos
```

#### Optional Configuration

**LLM API Keys** (for AI features):
```bash
# Claude (Anthropic)
ANTHROPIC_API_KEY=sk-ant-xxxxx

# OpenAI
OPENAI_API_KEY=sk-xxxxx

# Google Gemini
GOOGLE_API_KEY=xxxxx

# Default provider
DEFAULT_LLM_PROVIDER=claude
DEFAULT_LLM_MODEL=claude-3-5-sonnet-20241022
```

**Location Defaults**:
```bash
# Set your home location (for distance calculations)
# Format: latitude,longitude
DEFAULT_HOME_LOCATION=33.7490,-84.3880  # Atlanta, GA
```

**Image Processing**:
```bash
MAX_IMAGE_SIZE_MB=10
THUMBNAIL_SIZE=300
MEDIUM_SIZE=1200
LARGE_SIZE=2400
IMAGE_QUALITY=85
```

## Running the Application

### Quick Start (Docker)

1. **Start all services**:
```bash
docker-compose up -d
```

This will start:
- PostgreSQL (with PostGIS)
- Redis
- MinIO
- FastAPI Backend
- Celery Worker
- React Frontend

2. **Check service status**:
```bash
docker-compose ps
```

All services should show "Up" status.

3. **View logs**:
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
```

4. **Access the application**:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/api/docs
- **MinIO Console**: http://localhost:9001
  - Username: minio_access_key
  - Password: minio_secret_key

### Development Mode

#### Backend Only
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Set environment variables
export DATABASE_URL="postgresql://cabin_user:cabin_password@localhost:5432/cabin_tracker"
# ... (or use .env file)

# Run development server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend Only
```bash
cd frontend
npm install
npm run dev
```

### Database Setup

The database tables are automatically created on first startup.

To manually create/migrate:

```bash
# Create migration
docker-compose exec backend alembic revision --autogenerate -m "Initial migration"

# Apply migration
docker-compose exec backend alembic upgrade head
```

### Stopping the Application

```bash
# Stop services
docker-compose stop

# Stop and remove containers
docker-compose down

# Stop and remove everything (including volumes/data)
docker-compose down -v
```

## Troubleshooting

### Common Issues

#### 1. Port Already in Use

**Error**: `Bind for 0.0.0.0:8000 failed: port is already allocated`

**Solution**:
```bash
# Find process using port
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Change port in docker-compose.yml
# Or stop the conflicting service
```

#### 2. Database Connection Failed

**Error**: `could not connect to server`

**Solution**:
```bash
# Wait for PostgreSQL to be ready
docker-compose logs postgres

# Restart backend
docker-compose restart backend
```

#### 3. MinIO Bucket Not Created

**Error**: Images not uploading

**Solution**:
```bash
# Manually create bucket
docker-compose exec minio mc mb minio/cabin-photos
docker-compose exec minio mc anonymous set download minio/cabin-photos
```

#### 4. Frontend Can't Connect to Backend

**Error**: Network errors in browser console

**Solution**:
- Check backend is running: http://localhost:8000/health
- Verify CORS settings in `.env`
- Check frontend API URL in `frontend/src/services/api.ts`

#### 5. Permission Denied (Linux)

**Error**: Permission denied errors

**Solution**:
```bash
# Add user to docker group
sudo usermod -aG docker $USER

# Log out and back in
# Or restart session
newgrp docker
```

### Viewing Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f postgres
docker-compose logs -f redis

# Last 100 lines
docker-compose logs --tail=100 backend
```

### Resetting the Database

⚠️ **Warning**: This will delete all data!

```bash
# Stop services
docker-compose down

# Remove database volume
docker volume rm cabin-experience-tracker_postgres_data

# Restart
docker-compose up -d
```

### Rebuilding Containers

After changing `Dockerfile` or dependencies:

```bash
# Rebuild all
docker-compose build

# Rebuild specific service
docker-compose build backend

# Rebuild and restart
docker-compose up -d --build
```

## Production Deployment

### Preparation

1. **Security Checklist**:
   - [ ] Change all default passwords
   - [ ] Use strong SECRET_KEY
   - [ ] Set DEBUG=false
   - [ ] Configure HTTPS
   - [ ] Set up firewall
   - [ ] Regular backups
   - [ ] Update CORS_ORIGINS

2. **Environment Variables**:
```bash
ENVIRONMENT=production
DEBUG=false
SECRET_KEY=<strong-random-key>
ADMIN_PASSWORD=<strong-password>
MINIO_ACCESS_KEY=<strong-random-key>
MINIO_SECRET_KEY=<strong-random-key>
```

3. **Docker Compose Production**:
```bash
# Use production compose file
docker-compose -f docker-compose.prod.yml up -d
```

### Nginx Reverse Proxy

Create `/etc/nginx/sites-available/cabin-tracker`:

```nginx
server {
    listen 80;
    server_name your-domain.com;

    # Redirect to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com;

    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;

    # Frontend
    location / {
        proxy_pass http://localhost:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    # Backend API
    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    # MinIO (optional - for direct access)
    location /minio {
        proxy_pass http://localhost:9000;
        proxy_set_header Host $host;
    }
}
```

Enable and restart:
```bash
sudo ln -s /etc/nginx/sites-available/cabin-tracker /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### SSL Certificate (Let's Encrypt)

```bash
sudo apt-get install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

### Backup Strategy

```bash
# Database backup
docker-compose exec postgres pg_dump -U cabin_user cabin_tracker > backup.sql

# Or automated with cron
0 2 * * * docker-compose exec postgres pg_dump -U cabin_user cabin_tracker | gzip > /backups/cabin_$(date +\%Y\%m\%d).sql.gz
```

### Monitoring

```bash
# Check service health
docker-compose ps
curl http://localhost:8000/health

# Monitor logs
docker-compose logs -f --tail=100

# Resource usage
docker stats
```

### Updates

```bash
# Pull latest code
git pull origin main

# Rebuild and restart
docker-compose down
docker-compose build
docker-compose up -d

# Run migrations
docker-compose exec backend alembic upgrade head
```

## Next Steps

After successful setup:

1. Visit http://localhost:3000
2. Create your first cabin
3. Upload photos
4. Write reviews
5. Plan trips

See [User Guide](./user-guide.md) for detailed usage instructions.
