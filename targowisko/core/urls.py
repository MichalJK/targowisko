from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .forms import LogowanieForm
app_name = 'core'

urlpatterns = [
    path('', views.index, name='index'),
    path('kontakt/', views.kontakt, name='kontakt'),
    path('nowy/', views.nowy, name='nowy'),
    path('logowanie/', auth_views.LoginView.as_view(template_name='core/logowanie.html', authentication_form=LogowanieForm), name='logowanie'),
]