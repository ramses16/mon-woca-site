# core/consumers.py

import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth import get_user_model
from .models import Message  # ← importe ton modèle Message si tu l'as créé

User = get_user_model()


class ChatConsumer(AsyncWebsocketConsumer):
    """
    Consumer pour le chat support WOCA
    - Room globale : 'support_woca' (tous les utilisateurs et admins dans le même canal)
    - Messages sauvegardés en base (optionnel mais recommandé)
    - Distingue admin / utilisateur normal
    """

    async def connect(self):
        self.user = self.scope["user"]

        # Refuse les connexions non authentifiées
        if self.user.is_anonymous:
            await self.close()
            return

        # Nom de la room (ici fixe, mais tu peux la rendre dynamique si besoin)
        self.room_name = self.scope["url_route"]["kwargs"].get("room_name", "support_woca")
        self.room_group_name = f"chat_{self.room_name}"

        # Ajoute l'utilisateur au groupe de la room
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

        # Message système de bienvenue
        await self.send_system_message(
            f"Bienvenue {self.user.get_full_name() or self.user.username} "
            f"{'(Administrateur)' if self.user.is_staff else '(Utilisateur)'}"
        )

        # Option : charger l'historique des 30-50 derniers messages
        await self.send_history()


    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )


    # Réception d'un message du client
    async def receive(self, text_data):
        try:
            text_data_json = json.loads(text_data)
            message = text_data_json.get("message", "").strip()

            if not message:
                return

            # Sauvegarde en base de données (asynchrone)
            await self.save_message(message)

            # Envoi à tout le groupe
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    "type": "chat.message",
                    "message": message,
                    "sender": self.user.get_full_name() or self.user.username,
                    "sender_id": self.user.id,
                    "is_admin": self.user.is_staff,
                    "timestamp": self.get_now_iso(),
                }
            )

        except json.JSONDecodeError:
            pass  # message mal formé → on ignore silencieusement


    # Type handler pour les messages diffusés
    async def chat_message(self, event):
        await self.send(text_data=json.dumps({
            "type": "message",
            "message": event["message"],
            "sender": event["sender"],
            "sender_id": event["sender_id"],
            "is_admin": event["is_admin"],
            "timestamp": event["timestamp"],
        }))


    # ────────────────────────────────────────────────
    # Helpers
    # ────────────────────────────────────────────────

    async def send_system_message(self, text):
        await self.send(text_data=json.dumps({
            "type": "system",
            "message": text,
            "timestamp": self.get_now_iso(),
        }))


    @database_sync_to_async
    def save_message(self, content):
        if not hasattr(self, 'Message'):
            return  # Si pas de modèle Message, on skip

        Message.objects.create(
            sender=self.user,
            content=content,
            room=self.room_name
        )


    @database_sync_to_async
    def get_last_messages(self, limit=40):
        if not hasattr(self, 'Message'):
            return []

        qs = Message.objects.filter(room=self.room_name).order_by("-timestamp")[:limit]
        return [
            {
                "sender": m.sender.get_full_name() or m.sender.username,
                "sender_id": m.sender.id,
                "message": m.content,
                "is_admin": m.sender.is_staff,
                "timestamp": m.timestamp.isoformat(),
            }
            for m in reversed(qs)  # plus ancien → plus récent
        ]


    async def send_history(self):
        messages = await self.get_last_messages()
        for msg in messages:
            await self.send(text_data=json.dumps({
                "type": "message",
                **msg,
                "historical": True,
            }))


    def get_now_iso(self):
        from datetime import datetime
        return datetime.utcnow().isoformat() + "Z"