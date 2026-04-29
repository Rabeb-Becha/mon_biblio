from rest_framework import serializers
from .models import Categorie, Livre


class CategorieSerializer(serializers.ModelSerializer):
    """Serializer pour les catégories"""
    livres_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Categorie
        fields = ['id', 'nom', 'description', 'livres_count']
    
    def get_livres_count(self, obj):
        return obj.livres.count()


class LivreSerializer(serializers.ModelSerializer):
    """Serializer pour les livres"""
    # Côté front, on a besoin de :
    # - `categorie` : id (pour filtrer et sélectionner dans le modal)
    # - `categorie_nom` : libellé (pour affichage éventuel)
    categorie = serializers.PrimaryKeyRelatedField(
        queryset=Categorie.objects.all(),
        required=False,
        allow_null=True,
    )
    categorie_nom = serializers.CharField(source="categorie.nom", read_only=True)
    
    class Meta:
        model = Livre
        fields = [
            'id',
            'titre',
            'auteur',
            'isbn',
            'categorie',
            'categorie_nom',
            'annee',
            'editeur',
            'description',
            'etat',
            'couverture',
            'date_ajout',
            'date_modif',
        ]


class LivreListSerializer(serializers.ModelSerializer):
    """Serializer léger pour les listes de livres"""
    categorie_nom = serializers.CharField(source='categorie.nom', read_only=True)
    categorie = serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = Livre
        fields = [
            'id',
            'titre',
            'auteur',
            'isbn',
            'categorie',
            'categorie_nom',
            'annee',
            'etat',
            'couverture',
            'date_ajout',
        ]