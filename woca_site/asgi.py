"""
woca_site/asgi.py ASGI config for woca_site project.
It exposes the ASGI callable as a module-level variable named ``application``.
For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
Version minimale pour runserver (HTTP only, sans WebSocket pour l'instant)
"""
import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'woca_site.settings')

application = get_asgi_application()