# Django 5 Mass SMS - Setup Guide

## System Requirements

- **Python**: 3.12+
- **PostgreSQL**: 15+
- **Redis**: 7+ (for Celery and caching)
- **Twilio Account**: For SMS functionality
- **Git**: For version control

## Installation Steps

### Step 1: Clone Repository

```bash
git clone https://github.com/lordjson8/mass-sms-django.git
cd mass-sms-django
```

### Step 2: Create Virtual Environment

```bash
# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Configure Environment

```bash
cp .env.example .env
```

Edit `.env` with your settings:

```ini
# Django
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0

# Database (PostgreSQL)
DATABASE_ENGINE=django.db.backends.postgresql
DATABASE_NAME=mass_sms_db
DATABASE_USER=postgres
DATABASE_PASSWORD=your-password
DATABASE_HOST=localhost
DATABASE_PORT=5432

# Or use Neon (serverless PostgreSQL)
DATABASE_URL=postgresql://user:password@host/database

# Twilio
TWILIO_ACCOUNT_SID=your-twilio-account-sid
TWILIO_AUTH_TOKEN=your-twilio-auth-token
TWILIO_PHONE_NUMBER=+1234567890

# Redis
REDIS_URL=redis://localhost:6379/0
```

### Step 5: Setup PostgreSQL

#### Option A: Docker (Recommended)

```bash
docker run -d \
  -e POSTGRES_DB=mass_sms_db \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=postgres123 \
  -p 5432:5432 \
  postgres:15-alpine
```

#### Option B: Local Installation

**macOS**:
```bash
brew install postgresql@15
brew services start postgresql@15
creatdb mass_sms_db
```

**Linux (Ubuntu)**:
```bash
sudo apt-get install postgresql postgresql-contrib
sudo -u postgres createdb mass_sms_db
```

**Windows**:
- Download from [postgresql.org](https://www.postgresql.org/download/windows/)
- Use pgAdmin GUI to create database

### Step 6: Setup Redis

#### Option A: Docker (Recommended)

```bash
docker run -d -p 6379:6379 redis:7-alpine
```

#### Option B: Local Installation

**macOS**:
```bash
brew install redis
brew services start redis
```

**Linux (Ubuntu)**:
```bash
sudo apt-get install redis-server
sudo systemctl start redis-server
```

**Windows**:
- Download from [microsoft/redis](https://github.com/microsoftarchive/redis/releases)
- Or use WSL2 with Linux version

### Step 7: Run Database Migrations

```bash
python manage.py migrate
```

This creates all necessary tables.

### Step 8: Create Superuser

```bash
python manage.py createsuperuser
```

Enter your details:
- Email: admin@example.com
- Password: (your secure password)

### Step 9: Create Initial Data (Optional)

```bash
python manage.py shell
```

Then in Python shell:

```python
from django.contrib.auth import get_user_model
from apps.contacts.models import Category

User = get_user_model()
admin = User.objects.first()

# Create a test category
Category.objects.create(
    name="Test Category",
    created_by=admin
)

print("Initial data created!")
exit()
```

### Step 10: Start Services

#### Terminal 1: Redis (if not using Docker)

```bash
redis-server
```

#### Terminal 2: Celery Worker

```bash
celery -A config worker -l info
```

#### Terminal 3: Django Development Server

```bash
python manage.py runserver
```

Access the application:
- **API**: http://localhost:8000/api/
- **Swagger Docs**: http://localhost:8000/api/docs/
- **Admin Panel**: http://localhost:8000/admin/

## Environment Variables Reference

### Django Settings

| Variable | Description | Default |
|----------|-------------|----------|
| `DEBUG` | Debug mode | True |
| `SECRET_KEY` | Django secret key | (none) |
| `ALLOWED_HOSTS` | Allowed hostnames | localhost,127.0.0.1 |
| `DJANGO_SETTINGS_MODULE` | Settings module | config.settings |

### Database

| Variable | Description |
|----------|-------------||
| `DATABASE_ENGINE` | Database backend | django.db.backends.postgresql |
| `DATABASE_NAME` | Database name | mass_sms_db |
| `DATABASE_USER` | Database user | postgres |
| `DATABASE_PASSWORD` | Database password | (none) |
| `DATABASE_HOST` | Database host | localhost |
| `DATABASE_PORT` | Database port | 5432 |
| `DATABASE_URL` | Complete connection string | (optional) |

### Twilio

| Variable | Description |
|----------|-------------||
| `TWILIO_ACCOUNT_SID` | Twilio account SID |
| `TWILIO_AUTH_TOKEN` | Twilio auth token |
| `TWILIO_PHONE_NUMBER` | Twilio phone number |

### Redis & Caching

| Variable | Description | Default |
|----------|-------------|----------|
| `REDIS_URL` | Redis connection URL | redis://localhost:6379/0 |
| `CELERY_BROKER_URL` | Celery broker URL | redis://localhost:6379/0 |
| `CELERY_RESULT_BACKEND` | Celery result backend | redis://localhost:6379/0 |

### Email (Optional)

| Variable | Description |
|----------|-------------||
| `EMAIL_BACKEND` | Email backend | django.core.mail.backends.console.EmailBackend |
| `EMAIL_HOST` | SMTP host | smtp.gmail.com |
| `EMAIL_PORT` | SMTP port | 587 |
| `EMAIL_HOST_USER` | SMTP username |
| `EMAIL_HOST_PASSWORD` | SMTP password |

## Troubleshooting

### PostgreSQL Connection Error

```
Error: could not connect to server: Connection refused
```

**Solution**:
- Verify PostgreSQL is running: `psql --version`
- Start PostgreSQL service
- Check DATABASE_HOST and DATABASE_PORT in .env

### Redis Connection Error

```
Error: ConnectionError: Error -2 connecting to localhost:6379
```

**Solution**:
- Verify Redis is running: `redis-cli ping`
- Should return "PONG"
- Check REDIS_URL in .env

### Celery Tasks Not Processing

**Solution**:
1. Ensure Redis is running
2. Restart Celery worker: `celery -A config worker -l info`
3. Check Celery logs for errors

### Migration Errors

```
Error: relation "auth_user" does not exist
```

**Solution**:
```bash
python manage.py migrate --run-syncdb
python manage.py migrate
```

### Permission Denied on Linux

```
Permission denied: '/var/run/postgresql'
```

**Solution**:
```bash
sudo chown -R $USER /var/run/postgresql
sudo chmod 700 /var/run/postgresql
```

## Docker Setup (Alternative)

If you prefer Docker:

```bash
# Build and start all services
docker-compose up -d

# Run migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser

# View logs
docker-compose logs -f web

# Stop services
docker-compose down
```

## Neon PostgreSQL Setup

For serverless PostgreSQL (recommended for production):

1. Go to [neon.tech](https://neon.tech)
2. Create free account
3. Create new project
4. Copy connection string
5. Set `DATABASE_URL` in `.env`:

```ini
DATABASE_URL=postgresql://user:password@host/database?sslmode=require
```

Then run migrations:

```bash
python manage.py migrate
```

## Twilio Setup

1. Go to [twilio.com](https://www.twilio.com)
2. Create account
3. Go to Console Dashboard
4. Copy Account SID and Auth Token
5. Go to Phone Numbers → Manage Active Numbers
6. Copy your assigned phone number
7. Set environment variables:

```ini
TWILIO_ACCOUNT_SID=your-sid
TWILIO_AUTH_TOKEN=your-token
TWILIO_PHONE_NUMBER=+1234567890
```

## Next Steps

1. ✅ Complete installation
2. ✅ Create admin user
3. ✅ Test API endpoints
4. ✅ Configure Twilio webhooks
5. ✅ Deploy to production

See [README.md](README.md) for full documentation.
