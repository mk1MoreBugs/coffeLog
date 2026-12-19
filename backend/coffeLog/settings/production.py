"""
Production settings - для продакшен-окружения

Копируйте из base.py и добавьте prod-специфические настройки
"""
from .base import *


# Production-специфические настройки
DEBUG = False
ALLOWED_HOSTS = ['your-production-domain.com', 'www.your-production-domain.com']

# NEVER commit SECRET_KEY to version control!
SECRET_KEY = env('SECRET_KEY')

# Production database configuration
DATABASE_URL = env('DATABASE_URL')
DATABASES['default']['ENGINE'] = 'django.db.backends.postgresql_psycopg2'
DATABASES['default']['NAME'] = env('DB_NAME', default='coffeLog_prod')
DATABASES['default']['USER'] = env('DB_USER', default='coffeLog_prod')
DATABASES['default']['PASSWORD'] = env('DB_PASSWORD', default='change-me-prod')
DATABASES['default']['HOST'] = env('DB_HOST', default='production-db-host')
DATABASES['default']['PORT'] = env('DB_PORT', default='5432')

# Security settings - MUST BE TRUE in production!
SECURE_PROXY_SSL_HEADER = ('HTTP-X-Forwarded-Proto', 'https')
SECURE_REDIRECT = True
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
X_FRAME_OPTIONS = 'DENY'

# Add production-specific middleware
MIDDLEWARE.insert(0, 'security.common.SecuredMiddleware')
