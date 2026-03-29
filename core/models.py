from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.text import slugify
from ckeditor.fields import RichTextField
from django_countries.fields import CountryField
from phonenumber_field.modelfields import PhoneNumberField


class User(AbstractUser):
    """
    Modèle utilisateur personnalisé pour WOCA
    """
    first_name = models.CharField(_('Prénom'), max_length=150, blank=False)
    last_name = models.CharField(_('Nom'), max_length=150, blank=False)
    country = CountryField(_('Pays'), blank=True, null=True)
    phone = PhoneNumberField(
        _('Numéro de téléphone'),
        blank=True,
        null=True,
        region=None,
        help_text=_('Format international recommandé, ex: +237 691 11 84 42')
    )
    organization = models.CharField(
        _('Organisation / Institution'),
        max_length=150,
        blank=True,
        null=True,
        help_text=_('Ex: ONG, Ministère, Université...')
    )
    is_verified = models.BooleanField(
        _('Compte vérifié'),
        default=False,
        help_text=_('Cochez si l’utilisateur a confirmé son email ou son identité')
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _('Utilisateur')
        verbose_name_plural = _('Utilisateurs')
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}".strip() or self.username

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}".strip() or self.username


class News(models.Model):
    """
    Actualités et événements WOCA
    """
    title = models.CharField(_('Titre'), max_length=200)
    slug = models.SlugField(_('Slug'), max_length=250, unique=True, blank=True)
    content = RichTextField(_('Contenu'), config_name='default')
    image = models.ImageField(
        _('Image principale'),
        upload_to='news/%Y/%m/',
        blank=True,
        null=True
    )
    created_at = models.DateTimeField(_('Créé le'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Mis à jour le'), auto_now=True)
    is_published = models.BooleanField(_('Publié'), default=True)
    author = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name=_('Auteur'),
        related_name='news_articles'
    )

    class Meta:
        verbose_name = _('Actualité')
        verbose_name_plural = _('Actualités')
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Message(models.Model):
    """
    Messages du chat communautaire (réservé aux membres connectés)
    """
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    content = models.TextField(_('Contenu du message'))
    timestamp = models.DateTimeField(_('Envoyé le'), auto_now_add=True)
    room = models.CharField(_('Salon / Room'), max_length=100, default='support_woca')
    is_read = models.BooleanField(_('Lu'), default=False)

    class Meta:
        verbose_name = _('Message')
        verbose_name_plural = _('Messages')
        ordering = ['timestamp']

    def __str__(self):
        return f"{self.sender}: {self.content[:50]}..."

    def mark_as_read(self):
        if not self.is_read:
            self.is_read = True
            self.save(update_fields=['is_read'])


class SiteStat(models.Model):
    """
    Statistiques modifiables depuis l'admin
    """
    key = models.CharField(max_length=50, unique=True)
    value = models.PositiveIntegerField()
    description = models.CharField(max_length=200)
    icon = models.CharField(max_length=50)

    class Meta:
        verbose_name = _("Statistique du site")
        verbose_name_plural = _("Statistiques du site")
        ordering = ['id']

    def __str__(self):
        return f"{self.key}: {self.value}"

    @classmethod
    def get_stats(cls):
        return {
            stat.key: {
                'value': stat.value,
                'description': stat.description,
                'icon': stat.icon
            }
            for stat in cls.objects.all()
        }


class Document(models.Model):
    title = models.CharField(_("Titre"), max_length=255)
    slug = models.SlugField(_("Slug"), max_length=255, unique=True, blank=True)
    description = models.TextField(_("Description"), blank=True)
    file = models.FileField(_("Fichier"), upload_to='documents/%Y/%m/')
    document_type = models.CharField(
        max_length=20,
        choices=[
            ('pdf', 'PDF'),
            ('doc', 'Word / DOCX'),
            ('image', 'Image (PNG/JPG)'),
            ('excel', 'Excel / CSV'),
            ('other', 'Autre'),
        ],
        default='other'
    )
    is_public = models.BooleanField(_("Visible publiquement"), default=True)
    created_at = models.DateTimeField(_("Date d'ajout"), auto_now_add=True)
    updated_at = models.DateTimeField(_("Dernière modification"), auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = _("Document")
        verbose_name_plural = _("Documents")

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    @property
    def file_type(self):
        if not self.file:
            return 'other'
        ext = self.file.name.lower().rsplit('.', 1)[-1]
        if ext == 'pdf':
            return 'pdf'
        if ext in ('png', 'jpg', 'jpeg'):
            return 'image'
        if ext in ('doc', 'docx'):
            return 'doc'
        if ext in ('xls', 'xlsx', 'csv'):
            return 'excel'
        return 'other'

    @property
    def is_viewable_inline(self):
        return self.file_type in ('pdf', 'image')


# Signaux
from django.contrib.auth.signals import user_logged_in
from django.dispatch import receiver

@receiver(user_logged_in)
def welcome_notification(sender, user, request, **kwargs):
    pass  # À compléter plus tard si besoin