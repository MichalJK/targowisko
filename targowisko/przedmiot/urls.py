from django.urls import path

from . import views

app_name = 'przedmiot'

urlpatterns = [
    path('<int:pk>/', views.detal, name='detal'),
]