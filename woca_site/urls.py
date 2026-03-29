from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from django.contrib.sitemaps.views import sitemap
from django.views.i18n import set_language  # ← IMPORT AJOUTÉ pour le changement de langue
from core.sitemaps import StaticSitemap  # , NewsSitemap si tu l'utilises

# Sitemap pour SEO
sitemaps = {
    'static': StaticSitemap,
    # 'news': NewsSitemap,
}

urlpatterns = [
    path('admin/', admin.site.urls),
    path('i18n/', include('django.conf.urls.i18n')),  # inclut déjà set_language, mais on ajoute explicitement
    path('set-language/', set_language, name='set_language'),  # ← AJOUTÉ : nécessaire pour les forms POST de changement de langue
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='sitemap'),
    path('robots.txt', include('robots.urls')),  # si tu utilises django-robots
] + i18n_patterns(
    path('', include('core.urls')),
    prefix_default_language=False,  # affiche /accueil au lieu de /fr/accueil
)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)