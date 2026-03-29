# core/sitemaps.py
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

# Sitemap pour les pages statiques (comme Accueil, À propos, etc.)
class StaticSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.6

    def items(self):
        return [
            'home',
            'about',
            'interventions',
            'results',
            'governance',
            'partnerships',
            'news',
            'contact',
            'login',
            'register',
        ]

    def location(self, item):
        return reverse(item)

# Sitemap pour les actualités (à activer quand tu auras des News)
# class NewsSitemap(Sitemap):
#     changefreq = "daily"
#     priority = 0.9
#
#     def items(self):
#         return News.objects.order_by('-date_published')[:50]  # limite à 50 dernières
#
#     def lastmod(self, obj):
#         return obj.date_published