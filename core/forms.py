from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'country', 'phone', 'organization', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Personnalisation des champs
        self.fields['username'].widget.attrs.update({
            'placeholder': "Nom d'utilisateur",
            'class': 'form-control'
        })
        self.fields['first_name'].widget.attrs.update({'placeholder': 'Prénom'})
        self.fields['last_name'].widget.attrs.update({'placeholder': 'Nom'})
        self.fields['email'].widget.attrs.update({'placeholder': 'Adresse email'})
        self.fields['phone'].widget.attrs.update({'placeholder': '+237 690 846 183'})
        self.fields['organization'].widget.attrs.update({'placeholder': 'Organisation (facultatif)'})
        self.fields['password1'].widget.attrs.update({'placeholder': 'Mot de passe'})
        self.fields['password2'].widget.attrs.update({'placeholder': 'Confirmer le mot de passe'})