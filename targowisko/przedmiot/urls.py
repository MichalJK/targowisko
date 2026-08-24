from django.urls import path

from . import views

app_name = 'przedmiot'

urlpatterns = [
    path('nowy/', views.nowy, name='nowy'),
    path('<int:pk>/', views.detal, name='detal'),
]