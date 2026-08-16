from django.shortcuts import get_object_or_404, render

from .models import Przedmiot

def detal(request, pk):
    przedmiot = get_object_or_404(Przedmiot, pk=pk)
    przedmioty_powiazane = Przedmiot.objects.filter(kategoria=przedmiot.kategoria, sprzedane=False).exclude(pk=pk)[0:3]
    
    return render(request, 'przedmiot/detal.html', {
        'przedmiot': przedmiot,
        'przedmioty_powiazane': przedmioty_powiazane,
    })