from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.html import format_html
from django.template.response import TemplateResponse
from django.urls import path
from django.utils.translation import gettext_lazy as _
from .models import User, News, Message, SiteStat, Document


# ────────────────────────────────────────────────
# Enregistrement des modèles AVANT la classe AdminSite custom
# ────────────────────────────────────────────────

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'first_name', 'last_name', 'phone', 'organization', 'is_verified', 'is_active', 'date_joined')
    list_filter = ('is_active', 'is_verified', 'is_staff', 'date_joined')
    search_fields = ('username', 'first_name', 'last_name', 'email', 'phone')
    ordering = ('last_name', 'first_name')
    list_per_page = 20

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_('Informations personnelles'), {'fields': ('first_name', 'last_name', 'email', 'phone', 'organization', 'country')}),
        (_('Permissions'), {'fields': ('is_active', 'is_staff', 'is_superuser', 'is_verified', 'groups', 'user_permissions')}),
        (_('Dates importantes'), {'fields': ('last_login', 'date_joined')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'first_name', 'last_name', 'email', 'phone', 'organization', 'country', 'password1', 'password2'),
        }),
    )

    readonly_fields = ('last_login', 'date_joined')


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'is_published', 'preview_image', 'author')
    list_filter = ('is_published', 'created_at', 'author')
    search_fields = ('title', 'content')
    date_hierarchy = 'created_at'
    prepopulated_fields = {'slug': ('title',)}  # ✅ Déjà correct
    readonly_fields = ('created_at', 'updated_at')
    list_per_page = 20

    def preview_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 80px; border-radius: 6px;" />', obj.image.url)
        return "—"
    preview_image.short_description = _('Aperçu')


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('sender', 'short_content', 'timestamp', 'room', 'is_read')
    list_filter = ('timestamp', 'room', 'is_read')
    search_fields = ('content', 'sender__username')
    date_hierarchy = 'timestamp'
    readonly_fields = ('timestamp',)
    list_per_page = 50

    def short_content(self, obj):
        return obj.content[:80] + '...' if len(obj.content) > 80 else obj.content
    short_content.short_description = _('Contenu')


@admin.register(SiteStat)
class SiteStatAdmin(admin.ModelAdmin):
    list_display = ('key', 'value', 'description', 'icon')
    list_editable = ('value', 'description', 'icon')
    search_fields = ('key', 'description')
    list_filter = ('key',)
    list_per_page = 20


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('title', 'document_type', 'is_public', 'created_at', 'file_preview')
    list_filter = ('document_type', 'is_public', 'created_at')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')
    list_per_page = 20

    def file_preview(self, obj):
        if obj.file:
            return format_html('<a href="{}" target="_blank">📄 Voir</a>', obj.file.url)
        return "—"
    file_preview.short_description = _('Fichier')


# ────────────────────────────────────────────────
# AdminSite personnalisé (APRÈS les register)
# ────────────────────────────────────────────────

class WOCA_AdminSite(admin.AdminSite):
    site_header = 'Administration WOCA'
    site_title = 'WOCA Admin'
    index_title = 'Tableau de bord'

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('dashboard/', self.admin_view(self.dashboard_view), name='dashboard'),
        ]
        return custom_urls + urls

    def dashboard_view(self, request):
        stats = SiteStat.get_stats()
        context = {
            'title': 'Tableau de bord WOCA',
            'nb_users': User.objects.count(),
            'nb_news': News.objects.filter(is_published=True).count(),
            'nb_messages': Message.objects.count(),
            'stats': stats,
            **self.each_context(request),
        }
        return TemplateResponse(request, 'admin/dashboard.html', context)

    def index(self, request, extra_context=None):
        # PAS de redirection forcée → on montre l'index classique
        extra_context = extra_context or {}
        extra_context['title'] = 'Accueil Administration WOCA'
        return super().index(request, extra_context)


# ────────────────────────────────────────────────
# Activation du site admin personnalisé
# ────────────────────────────────────────────────
# Décommentez cette ligne si vous voulez utiliser le site admin personnalisé
# admin.site = WOCA_AdminSite(name='woca_admin')