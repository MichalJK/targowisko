from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from .models import Przedmiot
from .forms import PrzedmiotForm

def detal(request, pk):
    przedmiot = get_object_or_404(Przedmiot, pk=pk)
    przedmioty_powiazane = Przedmiot.objects.filter(kategoria=przedmiot.kategoria, sprzedane=False).exclude(pk=pk)[0:3]
    
    return render(request, 'przedmiot/detal.html', {
        'przedmiot': przedmiot,
        'przedmioty_powiazane': przedmioty_powiazane,
    })
    
@login_required
def nowy(request):
    form = PrzedmiotForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        przedmiot = form.save(commit=False)
        przedmiot.dodane_przez = request.user
        przedmiot.save()
        return redirect('przedmiot:detal', pk=przedmiot.pk)
    return render(request, 'przedmiot/nowy.html', {
        'form': form,
        'nazwa_przedmiotu': 'Dodaj nowy przedmiot',
    })
    