from django.urls import path
from . import views

urlpatterns = [
    # Pages principales
    path('', views.home, name='home'),
    path('a-propos/', views.about, name='about'),
    path('nos-actions/', views.interventions, name='interventions'),
    path('resultats/', views.results, name='results'),
    path('gouvernance/', views.governance, name='governance'),
    path('partenariats/', views.partnerships, name='partnerships'),
    path('actualites/', views.NewsListView.as_view(), name='news'),
    
    # Add this line for news detail page
    path('actualites/<slug:slug>/', views.NewsDetailView.as_view(), name='news_detail'),

    # Documentation (nouvelle page)
    path('documentation/', views.documentation, name='documentation'),

    # Contact & Auth
    path('contact/', views.contact, name='contact'),
    path('connexion/', views.user_login, name='login'),
    path('inscription/', views.register, name='register'),
    path('deconnexion/', views.user_logout, name='logout'),

    # Chat (protégé)
    path('chat/', views.chat_view, name='chat'),
    path('chat/<str:room_name>/', views.chat_room, name='chat_room'),
]