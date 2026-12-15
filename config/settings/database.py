"""
Database configuration for coffeLog v6 (Django 5 + PostgreSQL)
"""

from django.conf import settings


# Production database settings (PostgreSQL)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME', 'coffeLog_v6'),
        'USER': os.environ.get('DB_USER', 'coffeLog'),
        'PASSWORD': os.environ.get('DB_PASSWORD', 'change-me'),
        'HOST': os.environ.get('DB_HOST', 'localhost'),
        'PORT': os.environ.get('DB_PORT', 5432),
        
        # Additional settings for performance with large datasets
        'OPTIONS': {
            'connect_timeout': 10,
            'sslmode': 'require',
        },
    }
}


# =============================================================================
# Optional: PostgreSQL extensions (если нужно больше возможностей)
# =============================================================================
INSTALLED_APPS = [
    # Standard Django apps
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # REST Framework для API
    'rest_framework',
    'rest_framework.authtoken',
    
    # CoffeLog v6 apps
    'coffelogs.apps.CoffelogConfig',
]

# =============================================================================
# Optional: CORS для фронтенда (если фронтенд на другом порту)
# =============================================================================
if settings.DEBUG:
    ALLOWED_HOSTS = ['*']
