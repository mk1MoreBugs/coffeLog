import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent


def get_db_config():
    """Database configuration"""

    # PostgreSQL database
    env_db_name = os.environ.get('DB_NAME', 'coffelogs')
    env_db_user = os.environ.get('DB_USER', 'coffelogs')
    env_db_password = os.environ.get('DB_PASSWORD', 'coffelogs')

    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': env_db_name,
            'USER': env_db_user,
            'PASSWORD': env_db_password,
            'HOST': os.environ.get('POSTGRES_HOST', 'localhost'),
            'PORT': os.environ.get('POSTGRES_PORT', '5432'),
        }
    }

    return DATABASES
