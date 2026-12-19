"""
Development settings - for local development environment

Copy from base.py and add dev-specific overrides
"""
from .base import *


# Development-специфические настройки
DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# Дополнительные приложения для разработки
INSTALLED_APPS += [
    'django.contrib.admin',
    'django.contrib.authtoken',
]

# Логируем все запросы и ответы в разработку
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'coffeLog': {
            'handlers': ['console'],
            'level': 'DEBUG',
        },
    },
}
