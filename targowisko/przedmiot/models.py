from django.db import models
from django.contrib.auth.models import User

class Kategoria(models.Model):
    nazwa = models.CharField(max_length=255)

    class Meta:
        ordering = ('nazwa',)
        verbose_name_plural = 'Kategorie'
        
    def __str__(self):
        return self.nazwa
    
class Przedmiot(models.Model):
    kategoria = models.ForeignKey(Kategoria, related_name='przedmioty', on_delete=models.CASCADE)
    nazwa = models.CharField(max_length=255)
    opis = models.TextField(blank=True, null=True)
    cena = models.FloatField()
    obraz = models.ImageField(upload_to='obrazy', blank=True, null=True)
    sprzedane = models.BooleanField(default=False)
    dodane_przez = models.ForeignKey(User, related_name='przedmioty', on_delete=models.CASCADE)
    dodane = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ('nazwa',)
        verbose_name_plural = 'Przedmioty'
    def __str__(self):
        return self.nazwa