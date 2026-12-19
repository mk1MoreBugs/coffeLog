"""
WSGI config for coffeLog project.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.database')

application = get_wsgi_application()
