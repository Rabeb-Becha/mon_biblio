from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import AuthenticationForm
from django.urls import reverse_lazy
from django.db.models import Q, Count
from django.shortcuts import redirect
from .models import Livre, Categorie




class AccueilView(LoginRequiredMixin, TemplateView):
    template_name = 'bibliotheque/spa_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_livres']      = Livre.objects.count()
        context['total_categories']  = Categorie.objects.count()
        context['disponibles']       = Livre.objects.filter(etat='disponible').count()
        context['empruntes']         = Livre.objects.filter(etat='emprunte').count()
        context['derniers_livres']   = Livre.objects.order_by('-date_ajout')[:6]
        return context



class ConnexionView(LoginView):
    template_name = 'bibliotheque/connexion.html'
    authentication_form = AuthenticationForm
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('bibliotheque:accueil')


class DeconnexionView(LogoutView):
    next_page = reverse_lazy('bibliotheque:connexion')


class LivreListView(LoginRequiredMixin, ListView):
    model = Livre
    template_name = 'bibliotheque/livre_list.html'
    context_object_name = 'livres'
    paginate_by = 8  # Bonus pagination

    def get_queryset(self):
        queryset = super().get_queryset().select_related('categorie')

        # Recherche (bonus +1pt)
        search = self.request.GET.get('search', '')
        if search:
            queryset = queryset.filter(
                Q(titre__icontains=search) |
                Q(auteur__icontains=search) |
                Q(isbn__icontains=search) |
                Q(editeur__icontains=search)
            )

        # Filtre par catégorie
        cat = self.request.GET.get('categorie', '')
        if cat:
            queryset = queryset.filter(categorie__id=cat)

        # Filtre par état
        etat = self.request.GET.get('etat', '')
        if etat:
            queryset = queryset.filter(etat=etat)

        # Tri
        sort = self.request.GET.get('sort', 'titre')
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

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query']    = self.request.GET.get('search', '')
        context['current_sort']    = self.request.GET.get('sort', 'titre')
        context['current_cat']     = self.request.GET.get('categorie', '')
        context['current_etat']    = self.request.GET.get('etat', '')
        context['categories']      = Categorie.objects.all()
        context['etats']           = Livre.ETAT_CHOICES
        return context


class LivreDetailView(LoginRequiredMixin, DetailView):
    model = Livre
    template_name = 'bibliotheque/livre_detail.html'
    context_object_name = 'livre'


class LivreCreateView(LoginRequiredMixin, CreateView):
    model = Livre
    template_name = 'bibliotheque/livre_form.html'
    fields = ['titre', 'auteur', 'isbn', 'categorie', 'annee',
              'editeur', 'description', 'etat', 'couverture']
    success_url = reverse_lazy('bibliotheque:liste')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titre_page'] = 'Ajouter un livre'
        return context


class LivreUpdateView(LoginRequiredMixin, UpdateView):
    model = Livre
    template_name = 'bibliotheque/livre_form.html'
    fields = ['titre', 'auteur', 'isbn', 'categorie', 'annee',
              'editeur', 'description', 'etat', 'couverture']
    success_url = reverse_lazy('bibliotheque:liste')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titre_page'] = 'Modifier le livre'
        return context


class LivreDeleteView(LoginRequiredMixin, DeleteView):
    model = Livre
    template_name = 'bibliotheque/livre_confirm_delete.html'
    success_url = reverse_lazy('bibliotheque:liste')
    context_object_name = 'livre'




class CategorieListView(LoginRequiredMixin, ListView):
    model = Categorie
    template_name = 'bibliotheque/categorie_list.html'
    context_object_name = 'categories'

    def get_queryset(self):
        return Categorie.objects.annotate(nb_livres=Count('livres'))


class CategorieCreateView(LoginRequiredMixin, CreateView):
    model = Categorie
    template_name = 'bibliotheque/categorie_form.html'
    fields = ['nom', 'description']
    success_url = reverse_lazy('bibliotheque:categories')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titre_page'] = 'Ajouter une catégorie'
        return context


class CategorieUpdateView(LoginRequiredMixin, UpdateView):
    model = Categorie
    template_name = 'bibliotheque/categorie_form.html'
    fields = ['nom', 'description']
    success_url = reverse_lazy('bibliotheque:categories')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titre_page'] = 'Modifier la catégorie'
        return context


class CategorieDeleteView(LoginRequiredMixin, DeleteView):
    model = Categorie
    template_name = 'bibliotheque/categorie_confirm_delete.html'
    success_url = reverse_lazy('bibliotheque:categories')
    context_object_name = 'categorie'
