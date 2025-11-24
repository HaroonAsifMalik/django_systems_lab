"""
Production settings for Django project.
"""

import os

from .base import *

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.getenv('DJANGO_DEBUG', 'False').lower() == 'true'

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', SECRET_KEY)

# Allowed hosts - required when DEBUG is False
allowed_hosts_env = os.getenv('DJANGO_ALLOWED_HOSTS', '').strip()
if allowed_hosts_env:
    ALLOWED_HOSTS = [
        host.strip() for host in allowed_hosts_env.split(',') if host.strip()
    ]
else:
    ALLOWED_HOSTS = []

# Ensure ALLOWED_HOSTS is set when DEBUG is False
if not DEBUG and not ALLOWED_HOSTS:
    raise ValueError(
        "You must set DJANGO_ALLOWED_HOSTS environment variable when DEBUG is False. "
        "Example: export DJANGO_ALLOWED_HOSTS='example.com,www.example.com'"
    )

# Database configuration from DATABASE_URL if provided
database_url = os.getenv('DATABASE_URL')
if database_url:
    # Parse DATABASE_URL manually (format: postgresql://user:pass@host:port/dbname)
    if database_url.startswith('sqlite'):
        # SQLite format: sqlite:///path/to/db.sqlite3
        db_path = database_url.replace('sqlite:///', '')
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

# Security settings for production
if not DEBUG:
    SECURE_SSL_REDIRECT = (
        os.getenv('DJANGO_SECURE_SSL_REDIRECT', 'True').lower() == 'true'
    )
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    X_FRAME_OPTIONS = 'DENY'
