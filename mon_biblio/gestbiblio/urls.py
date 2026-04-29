from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('bibliotheque.api_urls')),  # API REST
    path('', include('bibliotheque.urls')),  # URLs de l'application
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
