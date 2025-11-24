"""
Local development settings for Django project.
"""

import os

from .base import *

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.getenv('DJANGO_DEBUG', 'True').lower() == 'true'

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', SECRET_KEY)

# Allowed hosts for local development
allowed_hosts_env = os.getenv('DJANGO_ALLOWED_HOSTS', '').strip()
if allowed_hosts_env:
    ALLOWED_HOSTS = [
        host.strip() for host in allowed_hosts_env.split(',') if host.strip()
    ]
else:
    # Default to common local development hosts
    ALLOWED_HOSTS = ['localhost', '127.0.0.1', '0.0.0.0']

# Database configuration from DATABASE_URL if provided
database_url = os.getenv('DATABASE_URL')
if database_url:
    if database_url.startswith('sqlite'):
        # SQLite format: sqlite:///path/to/db.sqlite3
        db_path = database_url.replace('sqlite:///', '')
        # Handle relative paths
        if not os.path.isabs(db_path):
            db_path = BASE_DIR / db_path
        DATABASES = {
            'default': {
                'ENGINE': 'django.db.backends.sqlite3',
                'NAME': db_path,
            }
        }
    else:
        # For other databases, you may want to use dj-database-url package
        # For now, keep default database config
        pass

# Email backend for local development (console backend prints emails to console)
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Static files settings for local development
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Media files settings for local development
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Development-specific middleware (if needed)
# You can add debug toolbar or other development tools here

# Logging configuration for local development
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
    'loggers': {
        'django': {
            'handlers': ['console'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}

# CORS settings for local development (if using CORS)
# CORS_ALLOWED_ORIGINS = ['http://localhost:3000', 'http://127.0.0.1:3000']

# Cache configuration for local development (simple memory cache)
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
    }
}

# Django REST Framework settings for local development
REST_FRAMEWORK = {
    **REST_FRAMEWORK,
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',  # More permissive for development
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '1000/hour',  # More lenient for development
        'user': '10000/hour',
    },
}
