# core/signals.py
"""
Signaux Django pour l'application core
Exemple : envoi d'email de bienvenue ou de notification à la connexion
"""

from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from django.utils.translation import gettext_lazy as _


@receiver(user_logged_in)
def send_welcome_notification(sender, user, request, **kwargs):
    """
    Signal déclenché à chaque connexion réussie d'un utilisateur.
    Envoie un email de bienvenue / notification personnalisé.
    """
    # Évite d'envoyer à chaque reconnexion (optionnel : tu peux commenter ce if)
    if not user.last_login:  # première connexion
        subject = _('Bienvenue sur Women and Climate Action !')
        message = _(
            f"Bonjour {user.first_name or user.username},\n\n"
            "Merci de vous être connecté(e) à la plateforme WOCA.\n"
            "Vous faites désormais partie de la communauté qui agit pour le climat et l'autonomisation des femmes.\n\n"
            "À bientôt pour de nouvelles actions !\n"
            "L'équipe WOCA"
        )
        from_email = settings.DEFAULT_FROM_EMAIL or 'no-reply@woca.cm'
        recipient_list = [user.email]

        try:
            send_mail(
                subject=subject,
                message=message,
                from_email=from_email,
                recipient_list=recipient_list,
                fail_silently=False,  # mettez True en production pour ne pas planter
            )
        except Exception as e:
            # Log l'erreur (optionnel : ajoute logging)
            print(f"Erreur envoi email bienvenue : {e}")
    else:
        # Option : envoi d'une notification à chaque connexion (ex. news récentes)
        pass  # à implémenter si tu veux