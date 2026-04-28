# bibliotheque/urls.py
from django.urls import path
from . import views

app_name = 'bibliotheque'

urlpatterns = [
    path('', views.AccueilView.as_view(), name='accueil'),
    path('connexion/', views.ConnexionView.as_view(), name='connexion'),
    path('deconnexion/', views.DeconnexionView.as_view(), name='deconnexion'),
    path('livres/', views.LivreListView.as_view(), name='liste'),
    path('livres/ajouter/', views.LivreCreateView.as_view(), name='ajouter'),
    path('livres/<int:pk>/', views.LivreDetailView.as_view(), name='detail'),
    path('livres/<int:pk>/modifier/', views.LivreUpdateView.as_view(), name='modifier'),
    path('livres/<int:pk>/supprimer/', views.LivreDeleteView.as_view(), name='supprimer'),
    path('categories/', views.CategorieListView.as_view(), name='categories'),
    path('categories/ajouter/', views.CategorieCreateView.as_view(), name='cat_ajouter'),
    path('categories/<int:pk>/modifier/', views.CategorieUpdateView.as_view(), name='cat_modifier'),
    path('categories/<int:pk>/supprimer/', views.CategorieDeleteView.as_view(), name='cat_supprimer'),
]