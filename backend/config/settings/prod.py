"""Настройки для production."""
import os

from .base import *  # noqa: F401,F403

DEBUG = False
SECRET_KEY = os.environ['DJANGO_SECRET_KEY']
ALLOWED_HOSTS = env_list('DJANGO_ALLOWED_HOSTS')  # noqa: F405

SECURE_PROXY_SSL_HEADER = ('HTTP-X-Forwarded-Proto', 'https')
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
X_FRAME_OPTIONS = 'DENY'
