"""Настройки для разработки (Docker Compose / локальный запуск)."""
import os

os.environ.setdefault(
    'DJANGO_SECRET_KEY',
    'dev-insecure-secret-key-change-me',
)

from .base import *  # noqa: E402,F401,F403

DEBUG = True
ALLOWED_HOSTS = env_list(  # noqa: F405
    'DJANGO_ALLOWED_HOSTS',
    'localhost,127.0.0.1,backend,0.0.0.0',
)
