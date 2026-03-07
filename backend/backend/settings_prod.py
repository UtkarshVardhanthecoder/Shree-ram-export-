"""Production settings — used on Render."""
from .settings import *
import os
import dj_database_url

SECRET_KEY = os.environ.get("SECRET_KEY", "change-me-in-production")

DEBUG = False

ALLOWED_HOSTS = [
    ".onrender.com",
    "localhost",
    "127.0.0.1",
]

# Frontend URL from env
FRONTEND_URL = os.environ.get("FRONTEND_URL", "https://shree-ram-export-hfxo.vercel.app")

# CORS settings
CORS_ALLOWED_ORIGINS = [
    "https://shree-ram-export-hfxo.vercel.app",
]

if FRONTEND_URL not in CORS_ALLOWED_ORIGINS:
    CORS_ALLOWED_ORIGINS.append(FRONTEND_URL)

CORS_ALLOW_CREDENTIALS = True


# CSRF settings
CSRF_TRUSTED_ORIGINS = [
    "https://shree-ram-export-hfxo.vercel.app",
]


# Database (Render PostgreSQL)
DATABASES = {
    "default": dj_database_url.config(
        default=os.environ.get(
            "DATABASE_URL",
            f"sqlite:///{BASE_DIR}/db.sqlite3"
        ),
        conn_max_age=600,
        ssl_require=False,
    )
}


# WhiteNoise static files
MIDDLEWARE.insert(1, "whitenoise.middleware.WhiteNoiseMiddleware")

STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"


# Media files
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media""""Production settings — used on Render."""
from .settings import *
import os
import dj_database_url

SECRET_KEY = os.environ.get('SECRET_KEY', 'change-me-in-production')

DEBUG = True

ALLOWED_HOSTS = [
    '.onrender.com',
    'localhost',
    '127.0.0.1',
]

# Allow your Vercel frontend domain
_frontend_url = os.environ.get('FRONTEND_URL', '').strip()
CORS_ALLOW_ALL_ORIGINS = True
CORS_ALLOWED_ORIGINS = [
    'https://shree-ram-export-hfxo.vercel.app',
]
# Also add any extra URL from env var
if _frontend_url.startswith('http') and _frontend_url not in CORS_ALLOWED_ORIGINS:
    CORS_ALLOWED_ORIGINS.append(_frontend_url)
CORS_ALLOW_CREDENTIALS = True

# Database — Render provides DATABASE_URL env var for PostgreSQL
DATABASES = {
    'default': dj_database_url.config(
        default=os.environ.get('DATABASE_URL', f'sqlite:///{BASE_DIR}/db.sqlite3'),
        conn_max_age=600,
        ssl_require=False,
    )
}

# Static files served by WhiteNoise
MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Media files (use external storage like S3 in real prod)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
