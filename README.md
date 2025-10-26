# FTC E-Commerce Platform - Docker Setup

## Quick Start

1. Copy the environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and set your values for:
   - `DJANGO_SECRET_KEY`
   - Database passwords
   - Email credentials
   - Google OAuth credentials

3. Build and start the containers:
   ```bash
   docker-compose up --build
   ```

4. Create a superuser (in a new terminal):
   ```bash
   docker-compose exec web python FTC/manage.py createsuperuser
   ```

5. Visit:
   - Main site: http://localhost:8000
   - Admin: http://localhost:8000/admin

## Development vs Production

### Development
- Uses the default Django settings
- Debug mode enabled
- SQLite option available (set `USE_SQLITE=1` in `.env`)

### Production
- Uses `settings_prod.py`
- Debug disabled
- MySQL database required
- Gunicorn server
- Static files via WhiteNoise

## Configuration

### Environment Variables

Key variables in `.env`:

```
# Django
DJANGO_SECRET_KEY=       # Your secret key
ALLOWED_HOSTS=          # Comma-separated hosts

# Database
DB_NAME=ftc            # Database name
DB_USER=ftcuser        # Database user
DB_PASSWORD=           # Database password
DB_ROOT_PASSWORD=      # MySQL root password

# Email (Gmail)
EMAIL_HOST_USER=       # Gmail address
EMAIL_HOST_PASSWORD=   # App password

# Google OAuth
GOOGLE_OAUTH_CLIENT_ID=     # OAuth client ID
GOOGLE_OAUTH_CLIENT_SECRET= # OAuth secret
```

### Database

- Default: MySQL 8.0
- Development: Can use SQLite (set `USE_SQLITE=1`)
- Data persisted in docker volume: `mysql_data`

### Static & Media Files

- Static files served by WhiteNoise
- Media files stored in docker volume
- Paths configured in Django settings

## Commands

Common operations:

```bash
# Start containers
docker-compose up

# Start in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop containers
docker-compose down

# Rebuild after changes
docker-compose up --build

# Run migrations
docker-compose exec web python FTC/manage.py migrate

# Create superuser
docker-compose exec web python FTC/manage.py createsuperuser

# Shell access
docker-compose exec web bash
docker-compose exec db mysql -u root -p

# Stop and remove volumes (careful!)
docker-compose down -v
```

## Deployment

For production:

1. Use strong passwords in `.env`
2. Set `DEBUG=False` in settings
3. Configure proper `ALLOWED_HOSTS`
4. Use HTTPS in production
5. Consider adding Nginx reverse proxy
6. Set up proper email backend
7. Configure backups for the database

## Troubleshooting

1. Database connection issues:
   - Check if MySQL container is running
   - Verify credentials in `.env`
   - Wait for MySQL to initialize

2. Static files missing:
   - Run `docker-compose exec web python FTC/manage.py collectstatic`

3. Permissions:
   - Files created in containers may need chmod/chown
   - Media uploads require proper volume permissions