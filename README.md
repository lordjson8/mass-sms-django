# Mass SMS - Django 5 Version

Enterprise-grade mass SMS platform with role-based access, contact management, delivery reporting, and audit trails built with **Django 5** and **Django REST Framework**.

## 🚀 Features

### Core Functionality
- **Role-Based Access**: Superadmin and Admin user management
- **Contact Management**: Organize phone numbers by categories with bulk CSV import
- **SMS Sending**: Send to all contacts or filtered by category via Twilio
- **Delivery Tracking**: Real-time SMS status reporting (Pending, Sent, Delivered, Failed)
- **Activity Logs**: Complete audit trail of all user actions
- **Analytics Dashboard**: SMS statistics and insights

### Advanced Features
- **Async Tasks**: Celery for background SMS processing
- **Caching**: Redis for performance optimization
- **API Documentation**: Swagger/OpenAPI with drf-spectacular
- **Real-time Webhooks**: Twilio webhook integration for delivery updates
- **Database Indexing**: Optimized queries for fast retrieval

## 🛠️ Tech Stack

| Component | Technology | Version |
|-----------|-----------|----------|
| **Backend** | Django | 5.0.1 |
| **API** | Django REST Framework | 3.14.0 |
| **Database** | PostgreSQL | 15+ |
| **SMS Service** | Twilio | 8.10.0 |
| **Task Queue** | Celery | 5.3.4 |
| **Cache** | Redis | 7+ |
| **Authentication** | Simple JWT | 5.3.2 |
| **Documentation** | drf-spectacular | 0.47.0 |

## 📋 Prerequisites

- **Python**: 3.12+
- **PostgreSQL**: 15+
- **Redis**: 7+
- **Twilio Account**: For SMS sending
- **Git**: Version control

## 🔧 Installation

### 1. Clone Repository
```bash
git clone https://github.com/lordjson8/mass-sms-django.git
cd mass-sms-django
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
cp .env.example .env
```

Edit `.env` with:
```ini
# Django
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_NAME=mass_sms_db
DATABASE_USER=postgres
DATABASE_PASSWORD=your-password
DATABASE_HOST=localhost
DATABASE_PORT=5432

# Twilio
TWILIO_ACCOUNT_SID=your-account-sid
TWILIO_AUTH_TOKEN=your-auth-token
TWILIO_PHONE_NUMBER=+1234567890

# Redis
REDIS_URL=redis://localhost:6379/0
```

### 5. Initialize Database
```bash
python manage.py migrate
python manage.py createsuperuser
```

### 6. Start Redis (Required for Celery)
```bash
# Using Docker
docker run -d -p 6379:6379 redis:7-alpine

# Or using Homebrew (macOS)
brew services start redis

# Or native Redis server
redis-server
```

### 7. Start Celery Worker
```bash
celery -A config worker -l info
```

### 8. Run Development Server
```bash
python manage.py runserver
```

Access application:
- **API**: http://localhost:8000/api/
- **API Docs (Swagger)**: http://localhost:8000/api/docs/
- **Admin Panel**: http://localhost:8000/admin/

## 🐳 Docker Setup

### Using Docker Compose
```bash
# Build and start all services
docker-compose up -d

# Run migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser

# View logs
docker-compose logs -f web
```

Services will be available at:
- **API**: http://localhost:8000
- **PostgreSQL**: localhost:5432
- **Redis**: localhost:6379
- **Celery**: Running in background

## 📚 API Documentation

### Authentication
```bash
POST   /api/token/                  # Obtain JWT token
POST   /api/token/refresh/          # Refresh token
GET    /api/users/me/               # Get current user
```

### Users (Superadmin)
```bash
GET    /api/users/                  # List all users
POST   /api/users/                  # Create admin user
GET    /api/users/{id}/             # Get user details
PATCH  /api/users/{id}/             # Update user
DELETE /api/users/{id}/             # Deactivate user
POST   /api/users/change_password/  # Change password
```

### Categories
```bash
GET    /api/categories/             # List categories
POST   /api/categories/             # Create category
GET    /api/categories/{id}/        # Get category
PATCH  /api/categories/{id}/        # Update category
DELETE /api/categories/{id}/        # Delete category
```

### Contacts
```bash
GET    /api/contacts/               # List contacts (paginated)
POST   /api/contacts/               # Create contact
GET    /api/contacts/{id}/          # Get contact
PATCH  /api/contacts/{id}/          # Update contact
DELETE /api/contacts/{id}/          # Delete contact
POST   /api/contacts/bulk_import/   # Bulk import CSV
```

### SMS
```bash
GET    /api/sms/                    # List SMS logs
POST   /api/sms/send/               # Send SMS
GET    /api/sms/{id}/               # Get SMS details
```

### Activity Logs
```bash
GET    /api/logs/activity/          # List activity logs
GET    /api/logs/activity/{id}/     # Get activity log
```

## 🔐 Security Features

- ✅ JWT authentication with token refresh
- ✅ Role-based access control (RBAC)
- ✅ Bcrypt password hashing
- ✅ CORS protection
- ✅ SQL injection prevention (ORM)
- ✅ CSRF protection
- ✅ Input validation with Pydantic
- ✅ Activity logging for compliance
- ✅ Rate limiting (configurable)

## 📊 Database Schema

### Users Table
- id, email, password, first_name, last_name
- role (SUPERADMIN/ADMIN)
- is_active, created_at, updated_at

### Categories Table
- id, name, created_by (FK: User)
- created_at, updated_at

### Contacts Table
- id, phone_number, category_id (FK: Category)
- created_at, updated_at

### SMS Logs Table
- id, sent_by (FK: User), recipient (FK: Contact)
- message, status (PENDING/SENT/DELIVERED/FAILED/BOUNCED)
- twilio_sid, error_message
- sent_at, delivered_at, failed_at, updated_at

### Activity Logs Table
- id, user_id (FK: User), action, details
- ip_address, user_agent, timestamp

## 🔄 Workflow

1. **Superadmin** creates Admin users
2. **Admin** manages:
   - Contact categories
   - Phone numbers (bulk import via CSV)
   - SMS campaigns
   - Delivery reports
   - Activity logs
3. **System** processes:
   - SMS sending via Twilio (async with Celery)
   - Delivery status updates via webhooks
   - Activity logging on all actions

## 📦 Project Structure

```
mass-sms-django/
├── config/                 # Project settings
│   ├── __init__.py
│   ├── settings.py        # Django settings
│   ├── urls.py            # URL routing
│   ├── wsgi.py            # WSGI config
│   └── celery.py          # Celery config
├── apps/
│   ├── accounts/          # User management
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   ├── contacts/          # Contact & category management
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   └── urls.py
│   ├── sms/               # SMS sending & logs
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── tasks.py       # Celery tasks
│   │   └── urls.py
│   └── logs/              # Activity logging
│       ├── models.py
│       ├── serializers.py
│       ├── views.py
│       └── urls.py
├── templates/             # HTML templates (if needed)
├── static/                # Static files (CSS, JS, images)
├── media/                 # User uploads
├── manage.py              # Django CLI
├── requirements.txt       # Python dependencies
├── .env.example           # Environment template
├── docker-compose.yml     # Docker services
├── Dockerfile             # Container config
├── README.md              # This file
└── .gitignore             # Git ignore patterns
```

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=apps

# Run specific app tests
pytest apps/accounts/

# Run with verbose output
pytest -v
```

## 📈 Performance Optimization

- **Database Indexing**: Indexed on frequently queried fields
- **Query Optimization**: Select_related and prefetch_related
- **Caching**: Redis for category and user caching
- **Async Processing**: Celery for SMS sending
- **Pagination**: Default 20 items per page
- **Static Files**: WhiteNoise for efficient serving

## 🚀 Deployment

### Vercel/Railway

1. Push code to GitHub
2. Connect repository to hosting platform
3. Add environment variables
4. Deploy

### Docker

```bash
# Build image
docker build -t mass-sms-django .

# Run container
docker run -p 8000:8000 --env-file .env mass-sms-django
```

### Gunicorn + Nginx

```bash
# Run with Gunicorn
gunicorn config.wsgi:application --bind 0.0.0.0:8000

# Configure Nginx as reverse proxy
# (See deployment docs)
```

## 📝 Configuration

### Twilio Webhook Setup

1. Go to [Twilio Console](https://console.twilio.com)
2. Select Phone Number
3. Set Webhook URL: `https://yourdomain.com/api/sms/webhook/`
4. Method: POST
5. Save

### Environment Variables

See `.env.example` for all available settings.

## 🔧 Management Commands

```bash
# Create superuser
python manage.py createsuperuser

# Create test data
python manage.py shell < seed_data.py

# Run migrations
python manage.py migrate

# Make migrations
python manage.py makemigrations

# Django shell
python manage.py shell

# Collect static files
python manage.py collectstatic
```

## 📖 Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Celery Documentation](https://docs.celeryproject.org/)
- [Twilio SMS API](https://www.twilio.com/docs/sms)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Redis Documentation](https://redis.io/docs/)

## 📄 License

MIT License - See LICENSE file

## 🤝 Contributing

See CONTRIBUTING.md for guidelines.

## 📞 Support

For issues and questions:
1. Check existing [GitHub Issues](https://github.com/lordjson8/mass-sms-django/issues)
2. Create new issue with detailed description
3. Include error logs and environment details

---

**Built with Django 5 & Django REST Framework** ⚡
