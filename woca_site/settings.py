import os
from pathlib import Path
from django.utils.translation import gettext_lazy as _

# ------------------------------------------------------------------------------
# Chemins du projet
# ------------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

# ------------------------------------------------------------------------------
# Sécurité - CONFIGURATION PRODUCTION (PythonAnywhere)
# ------------------------------------------------------------------------------
SECRET_KEY = 'WOCA2026@---keyweb'  # ← CHANGE ÇA OBLIGATOIREMENT !

DEBUG = False   # ← Très important en production

ALLOWED_HOSTS = ['*']   # Pour PythonAnywhere (temporairement large)

# ------------------------------------------------------------------------------
# Applications installées (ordre logique : Django → tierces → locales)
# ------------------------------------------------------------------------------
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.sites',
    'django.contrib.sitemaps',
    'django.contrib.humanize',

    # Tierces
    'ckeditor',
    'ckeditor_uploader',
    'meta',
    'robots',
    'django_countries',
    'phonenumber_field',

    # Locale
    'core.apps.CoreConfig',
]

# ------------------------------------------------------------------------------
# Middleware
# ------------------------------------------------------------------------------
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# ------------------------------------------------------------------------------
# Configuration générale
# ------------------------------------------------------------------------------
ROOT_URLCONF = 'woca_site.urls'
WSGI_APPLICATION = 'woca_site.wsgi.application'

# ------------------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------------------
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'django.template.context_processors.i18n',
                'django.template.context_processors.static',
                'django.template.context_processors.media',
            ],
        },
    },
]

# ------------------------------------------------------------------------------
# Internationalisation & Multilingue
# ------------------------------------------------------------------------------
LANGUAGE_CODE = 'fr'
LANGUAGES = [
    ('fr', _('Français')),
    ('en', _('English')),
]
USE_I18N = True
USE_L10N = True
USE_TZ = True
TIME_ZONE = 'Africa/Douala'
LOCALE_PATHS = [BASE_DIR / 'locale']

# ------------------------------------------------------------------------------
# Base de données (SQLite - adapté pour PythonAnywhere gratuit)
# ------------------------------------------------------------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# ------------------------------------------------------------------------------
# Fichiers statiques et médias
# ------------------------------------------------------------------------------
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'          # ← Important pour PythonAnywhere
STATICFILES_DIRS = [BASE_DIR / 'static']

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ------------------------------------------------------------------------------
# Authentification
# ------------------------------------------------------------------------------
AUTH_USER_MODEL = 'core.User'

# ------------------------------------------------------------------------------
# CKEditor
# ------------------------------------------------------------------------------
CKEDITOR_UPLOAD_PATH = "uploads/"
CKEDITOR_CONFIGS = {
    'default': {
        'toolbar': 'full',
        'height': 400,
        'width': '100%',
        'filebrowserUploadUrl': '/ckeditor/upload/',
        'extraPlugins': 'uploadimage',
    },
}

# ------------------------------------------------------------------------------
# SEO (django-meta) - Adapté pour PythonAnywhere
# ------------------------------------------------------------------------------
META_SITE_PROTOCOL = 'https'
META_SITE_DOMAIN = 'ramses16.pythonanywhere.com'   # ← CHANGE avec ton vrai username PythonAnywhere !
META_USE_OG_PROPERTIES = True
META_USE_TWITTER_PROPERTIES = True
META_USE_SCHEMAORG_PROPERTIES = True
META_INCLUDE_KEYWORDS = False

# ------------------------------------------------------------------------------
# Sites Framework
# ------------------------------------------------------------------------------
SITE_ID = 1

# ------------------------------------------------------------------------------
# Email (console pour le moment)
# ------------------------------------------------------------------------------
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# ------------------------------------------------------------------------------
# Ignorer certains warnings CKEditor
# ------------------------------------------------------------------------------
SILENCED_SYSTEM_CHECKS = ['ckeditor.W001']

# ------------------------------------------------------------------------------
# Sécurité supplémentaire (adapté PythonAnywhere)
# ------------------------------------------------------------------------------
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False