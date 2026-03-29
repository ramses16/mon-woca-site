from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from django.utils.translation import gettext_lazy as _
from django.views.generic import ListView, DetailView
from django.contrib.auth.decorators import login_required
from meta.views import Meta
from django_countries import countries

# Formulaire d'inscription personnalisé
from .forms import CustomUserCreationForm

from .models import News, SiteStat, Document, Message


def get_language(request):
    lang = getattr(request, 'LANGUAGE_CODE', None)
    if not lang or lang not in ['fr', 'en']:
        lang = 'fr'
    return lang


# ====================== VUES PRINCIPALES ======================

def home(request):
    lang = get_language(request)
    odd_images = ['odd/odd5.png', 'odd/odd13.png', 'odd/odd16.png', 'odd/odd17.png']
    
    meta = Meta(
        title=_('Agir ensemble pour la planète et pour les femmes | WOCA'),
        description=_('WOCA – Women and Climate Action est une association légalement reconnue au Cameroun.'),
        keywords='climat, femmes, leadership féminin, justice climatique, Cameroun',
        image='/static/images/og-home.jpg',
    )
    
    context = {
        'meta': meta,
        'title': _('Agir ensemble pour la planète et pour les femmes'),
        'odd_images': odd_images,
        'current_language': lang,
    }
    return render(request, 'core/home.html', context)


def about(request):
    lang = get_language(request)
    stats = SiteStat.get_stats() if hasattr(SiteStat, 'get_stats') else {}
    
    meta = Meta(
        title=_('À propos de WOCA – Leadership féminin et justice climatique'),
        description=_('Découvrez la vision, mission et valeurs de Women and Climate Action.'),
        image='/static/images/og-about.jpg'
    )
    context = {
        'meta': meta,
        'title': _('À propos de WOCA'),
        'stats': stats,
        'current_language': lang,
    }
    return render(request, 'core/about.html', context)


def interventions(request):
    lang = get_language(request)
    meta = Meta(
        title=_('Axes d’intervention de WOCA'),
        description=_('Découvrez nos actions en climat, leadership féminin et paix environnementale.'),
        image='/static/images/og-interventions.jpg'
    )
    context = {
        'meta': meta,
        'title': _('Nos axes d’intervention'),
        'current_language': lang,
    }
    return render(request, 'core/interventions.html', context)


def results(request):
    lang = get_language(request)
    meta = Meta(
        title=_('Résultats et impact de WOCA'),
        description=_('Plus de 500 jeunes sensibilisés, 150 femmes formées.'),
        image='/static/images/og-results.jpg'
    )
    context = {
        'meta': meta,
        'title': _('Nos résultats'),
        'current_language': lang,
    }
    return render(request, 'core/results.html', context)


def governance(request):
    lang = get_language(request)
    meta = Meta(
        title=_('Gouvernance de WOCA'),
        description=_('Notre équipe et gouvernance structurée.'),
        image='/static/images/og-governance.jpg'
    )
    context = {
        'meta': meta,
        'title': _('Gouvernance'),
        'current_language': lang,
    }
    return render(request, 'core/governance.html', context)


def partnerships(request):
    lang = get_language(request)
    meta = Meta(
        title=_('Partenariats avec WOCA'),
        description=_('Rejoignez-nous pour des projets sur climat, genre et paix.'),
        image='/static/images/og-partnerships.jpg'
    )
    context = {
        'meta': meta,
        'title': _('Partenariats'),
        'current_language': lang,
    }
    return render(request, 'core/partnerships.html', context)


def documentation(request):
    lang = get_language(request)
    documents = Document.objects.filter(is_public=True).order_by('-created_at')
    
    meta = Meta(
        title=_('Documentation - WOCA'),
        description=_('Téléchargez les rapports et guides officiels.'),
        image='/static/images/og-documentation.jpg'
    )
    context = {
        'meta': meta,
        'documents': documents,
        'current_language': lang,
    }
    return render(request, 'core/documentation.html', context)


def contact(request):
    lang = get_language(request)
    meta = Meta(
        title=_('Contactez WOCA'),
        description=_('Email, téléphone, réseaux sociaux. Basé à Yaoundé.'),
        image='/static/images/og-contact.jpg'
    )
    context = {
        'meta': meta,
        'current_language': lang,
    }
    return render(request, 'core/contact.html', context)


# ====================== AUTHENTIFICATION ======================

def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    lang = get_language(request)
    meta = Meta(
        title=_('Inscription à WOCA – Devenez membre'),
        description=_('Rejoignez la communauté WOCA.'),
        keywords='inscription WOCA',
    )

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.first_name = form.cleaned_data.get('first_name', '')
            user.last_name = form.cleaned_data.get('last_name', '')
            user.email = form.cleaned_data.get('email', '')
            user.country = form.cleaned_data.get('country', '')
            user.phone = form.cleaned_data.get('phone', '')
            user.organization = form.cleaned_data.get('organization', '')
            user.save()
            
            login(request, user)
            messages.success(request, _('Inscription réussie ! Bienvenue, {}').format(
                user.get_full_name() or user.username))
            return redirect('home')
        else:
            messages.error(request, _('Veuillez corriger les erreurs dans le formulaire.'))
    else:
        form = CustomUserCreationForm()

    context = {
        'meta': meta,
        'form': form,
        'countries': countries,
        'current_language': lang,
    }
    return render(request, 'core/register.html', context)


def user_login(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    lang = get_language(request)
    meta = Meta(
        title=_('Connexion à l’espace membre WOCA'),
        keywords='connexion WOCA',
    )

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_active:
            login(request, user)
            messages.success(request, _('Connexion réussie !'))
            return redirect('home')
        else:
            messages.error(request, _('Identifiants incorrects.'))

    context = {'meta': meta, 'current_language': lang}
    return render(request, 'core/login.html', context)


def user_logout(request):
    logout(request)
    messages.success(request, _('Vous avez été déconnecté avec succès.'))
    return redirect('home')


# ====================== CHAT ======================

@login_required
def chat_view(request):
    lang = get_language(request)
    meta = Meta(title=_('Chat WOCA – Discussions membres'))
    context = {
        'meta': meta,
        'room_name': 'general',
        'current_language': lang,
    }
    return render(request, 'core/chat.html', context)


@login_required
def chat_room(request, room_name='support_woca'):
    lang = get_language(request)
    meta = Meta(title=_('Chat Room %(room_name)s') % {'room_name': room_name})
    context = {
        'meta': meta,
        'room_name': room_name,
        'current_language': lang,
    }
    return render(request, 'core/chat.html', context)


# ====================== ACTUALITÉS ======================

class NewsListView(ListView):
    model = News
    template_name = 'core/news.html'
    context_object_name = 'news_list'
    paginate_by = 10
    ordering = ['-created_at']

    def get_queryset(self):
        return News.objects.filter(is_published=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_language'] = get_language(self.request)
        return context


class NewsDetailView(DetailView):
    model = News
    template_name = 'core/news_detail.html'
    context_object_name = 'news'

    def get_queryset(self):
        return News.objects.filter(is_published=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_language'] = get_language(self.request)
        return context