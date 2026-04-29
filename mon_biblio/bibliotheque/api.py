from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db.models import Q, Count
from .models import Livre, Categorie
from .serializers import LivreSerializer, LivreListSerializer, CategorieSerializer


class CategorieViewSet(viewsets.ModelViewSet):
    """ViewSet pour les catégories"""
    queryset = Categorie.objects.all()
    serializer_class = CategorieSerializer
    permission_classes = [IsAuthenticated]
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return super().get_permissions()


class LivreViewSet(viewsets.ModelViewSet):
    """ViewSet pour les livres"""
    queryset = Livre.objects.all().select_related('categorie')
    permission_classes = [IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return LivreListSerializer
        return LivreSerializer
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return super().get_permissions()
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Recherche
        search = self.request.query_params.get('search', '')
        if search:
            queryset = queryset.filter(
                Q(titre__icontains=search) |
                Q(auteur__icontains=search) |
                Q(isbn__icontains=search)
            )
        
        # Filtre par catégorie
        categorie = self.request.query_params.get('categorie', '')
        if categorie:
            queryset = queryset.filter(categorie__id=categorie)
        
        # Filtre par état
        etat = self.request.query_params.get('etat', '')
        if etat:
            queryset = queryset.filter(etat=etat)
        
        # Tri
        sort = self.request.query_params.get('sort', 'titre')
        valid_sorts = [
            'titre',
            '-titre',
            'auteur',
            '-auteur',
            'annee',
            '-annee',
            'date_ajout',
            '-date_ajout',
        ]
        if sort in valid_sorts:
            queryset = queryset.order_by(sort)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Statistiques pour le dashboard"""
        return Response({
            'total_livres': Livre.objects.count(),
            'total_categories': Categorie.objects.count(),
            'disponibles': Livre.objects.filter(etat='disponible').count(),
            'empruntes': Livre.objects.filter(etat='emprunte').count(),
        })
    
    @action(detail=False, methods=['get'])
    def recent(self, request):
        """Derniers livres ajoutés"""
        livres = Livre.objects.order_by('-date_ajout')[:6]
        serializer = self.get_serializer(livres, many=True)
        return Response(serializer.data)