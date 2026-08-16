from django.shortcuts import render

from przedmiot.models import Kategoria, Przedmiot

def index(request):
    przedmioty = Przedmiot.objects.filter(sprzedane=False)
    kategorie = Kategoria.objects.all()
    return render(request, 'core/index.html', {
        'kategorie': kategorie,
        'przedmioty': przedmioty,
    })

def contact(request):
    return render(request, 'core/contact.html')
