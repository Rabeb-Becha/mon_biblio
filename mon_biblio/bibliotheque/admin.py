from django.contrib import admin
from .models import Livre, Categorie


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ('nom', 'description')
    search_fields = ('nom',)


@admin.register(Livre)
class LivreAdmin(admin.ModelAdmin):
    list_display  = ('titre', 'auteur', 'categorie', 'annee', 'etat', 'date_ajout')
    list_filter   = ('etat', 'categorie', 'date_ajout')
    search_fields = ('titre', 'auteur', 'isbn')
    ordering      = ('titre',)
    list_editable = ('etat',)
