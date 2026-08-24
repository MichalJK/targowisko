from django import forms
from .models import Przedmiot

class PrzedmiotForm(forms.ModelForm):
    class Meta:
        model = Przedmiot
        fields = ['nazwa', 'opis', 'cena', 'obraz', 'kategoria']
        widgets = {
            'nazwa': forms.TextInput(attrs={'class': 'form-input'}),
            'opis': forms.Textarea(attrs={'class': 'form-textarea'}),
            'cena': forms.NumberInput(attrs={'class': 'form-input'}),
            'obraz': forms.ClearableFileInput(attrs={'class': 'form-input'}),
            'kategoria': forms.Select(attrs={'class': 'form-select'}),
        }