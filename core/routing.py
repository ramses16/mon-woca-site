# core/routing.py

from django.urls import re_path

from . import consumers

websocket_urlpatterns = [
    # Route principale pour le chat support
    # Exemple d'URL : ws://localhost:8000/ws/chat/support_woca/
    # ou ws://localhost:8000/ws/chat/general/
    re_path(
        r'ws/chat/(?P<room_name>\w+)/$',
        consumers.ChatConsumer.as_asgi(),
        name='chat_room'
    ),

    # Variante fixe si tu veux une seule room sans paramètre
    # re_path(
    #     r'ws/chat/$',
    #     consumers.ChatConsumer.as_asgi(),
    #     name='chat_global'
    # ),

    # Tu peux ajouter d'autres routes WebSocket plus tard si besoin
    # ex: notifications en temps réel, chat privé, etc.
    # re_path(r'ws/notifications/$', consumers.NotificationConsumer.as_asgi()),
]