
from django.contrib import admin
from django.urls import include, path
#from core.views import index, kontakt
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', include('core.urls')),
    path('przedmioty/', include('przedmiot.urls')),
    path('admin/', admin.site.urls),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
