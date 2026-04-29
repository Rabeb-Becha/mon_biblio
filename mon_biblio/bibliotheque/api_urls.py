# bibliotheque/api_urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import api

app_name = 'api'

router = DefaultRouter()
router.register(r'categories', api.CategorieViewSet, basename='categorie')
router.register(r'livres', api.LivreViewSet, basename='livre')

urlpatterns = [
    path('', include(router.urls)),
]