from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

class LogowanieForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Nazwa użytkownika',
        'class': 'w-full px-6 py-4 roudend-xl',
         }))
    
    password = forms.CharField(widget=forms.TextInput(attrs={
                'placeholder': 'Hasło',
                'class': 'w-full px-6 py-4 roudend-xl',
                 }))
    
class NowyUzytkownikForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
        
    username = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Nazwa użytkownika',
        'class': 'w-full px-6 py-4 roudend-xl',
         }))
    
    email = forms.CharField(widget=forms.TextInput(attrs={
            'placeholder': 'Twój email',
            'class': 'w-full px-6 py-4 roudend-xl',
             }))
    
    password1 = forms.CharField(widget=forms.TextInput(attrs={
            'placeholder': 'Hasło',
            'class': 'w-full px-6 py-4 roudend-xl',
             }))
    
    password2 = forms.CharField(widget=forms.TextInput(attrs={
            'placeholder': 'Powtórz hasło',
            'class': 'w-full px-6 py-4 roudend-xl',
             }))
"""
    def save(self, commit=True):
        user = super(NowyUzytkownikForm, self).save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user
"""