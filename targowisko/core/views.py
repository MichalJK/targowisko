from django.shortcuts import redirect, render
from przedmiot.models import Kategoria, Przedmiot
from .forms import NowyUzytkownikForm

def index(request):
    przedmioty = Przedmiot.objects.filter(sprzedane=False)
    kategorie = Kategoria.objects.all()
    return render(request, 'core/index.html', {
        'kategorie': kategorie,
        'przedmioty': przedmioty,
    })

def kontakt(request):
    return render(request, 'core/kontakt.html')

def nowy(request):
    if request.method == 'POST':
        form = NowyUzytkownikForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/login/')
    else:
        form = NowyUzytkownikForm()
    
    return render(request, 'core/nowy.html', {
        'form': form
    })