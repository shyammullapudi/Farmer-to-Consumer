"""
Production-oriented settings overrides.
Usage: set DJANGO_SETTINGS_MODULE=FTC.settings_prod (or export in systemd/unit)
This file imports all base settings from `FTC.settings` and applies production-safe
overrides that should be driven by environment variables.
"""
import os
from .settings import *  # noqa: F401,F403 - import base settings

# Ensure DEBUG is disabled in production
DEBUG = False

# ALLOWED_HOSTS should be set via environment variable, comma-separated
_allowed = os.environ.get('ALLOWED_HOSTS', '')
if _allowed:
    ALLOWED_HOSTS = [h.strip() for h in _allowed.split(',') if h.strip()]
else:
    ALLOWED_HOSTS = []

# Secret key must be present in environment in production
DJANGO_SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')
if DJANGO_SECRET_KEY:
    SECRET_KEY = DJANGO_SECRET_KEY

# Email credentials (do not store in code)
if os.environ.get('EMAIL_HOST_PASSWORD'):
    EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD')
if os.environ.get('EMAIL_HOST_USER'):
    EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER')
if os.environ.get('DEFAULT_FROM_EMAIL'):
    DEFAULT_FROM_EMAIL = os.environ.get('DEFAULT_FROM_EMAIL')
if os.environ.get('ADMIN_EMAIL'):
    ADMIN_EMAIL = os.environ.get('ADMIN_EMAIL')

# Google OAuth
if os.environ.get('GOOGLE_OAUTH_CLIENT_ID'):
    GOOGLE_OAUTH_CLIENT_ID = os.environ.get('GOOGLE_OAUTH_CLIENT_ID')
if os.environ.get('GOOGLE_OAUTH_CLIENT_SECRET'):
    GOOGLE_OAUTH_CLIENT_SECRET = os.environ.get('GOOGLE_OAUTH_CLIENT_SECRET')
if os.environ.get('GOOGLE_OAUTH_REDIRECT_URI'):
    GOOGLE_OAUTH_REDIRECT_URI = os.environ.get('GOOGLE_OAUTH_REDIRECT_URI')

# Security-related production settings
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = int(os.environ.get('SECURE_HSTS_SECONDS', 31536000))
SECURE_HSTS_INCLUDE_SUBDOMAINS = os.environ.get('SECURE_HSTS_INCLUDE_SUBDOMAINS', 'True') in ['True', 'true', '1']
SECURE_HSTS_PRELOAD = os.environ.get('SECURE_HSTS_PRELOAD', 'True') in ['True', 'true', '1']
SECURE_SSL_REDIRECT = os.environ.get('SECURE_SSL_REDIRECT', 'True') in ['True', 'true', '1']

# Static files: in production, collectstatic should have been run and static files served by the webserver
STATIC_ROOT = os.environ.get('STATIC_ROOT', os.path.join(BASE_DIR, 'staticfiles'))

# Database: prefer DATABASE_URL if provided (not implemented here), otherwise ensure the
# default DB is production-ready (user should set appropriate env vars or update DATABASES)

# Logging: minimally write errors to stderr/file (left basic; extend as needed)
LOGGING = globals().get('LOGGING', {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': os.environ.get('DJANGO_LOG_LEVEL', 'WARNING'),
    },
})
