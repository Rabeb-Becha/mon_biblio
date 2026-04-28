from django.db import models
from django.urls import reverse


class Categorie(models.Model):
    """Table des catégories de livres"""
    nom = models.CharField('Nom', max_length=100)
    description = models.TextField('Description', blank=True)

    class Meta:
        ordering = ['nom']
        verbose_name = 'Catégorie'
        verbose_name_plural = 'Catégories'

    def __str__(self):
        return self.nom


class Livre(models.Model):
    """Table principale des livres"""
    ETAT_CHOICES = [
        ('disponible', 'Disponible'),
        ('emprunte',   'Emprunté'),
        ('reserve',    'Réservé'),
    ]

    titre        = models.CharField('Titre', max_length=200)
    auteur       = models.CharField('Auteur', max_length=150)
    isbn         = models.CharField('ISBN', max_length=20, blank=True)
    categorie    = models.ForeignKey(
                       Categorie,
                       on_delete=models.SET_NULL,
                       null=True, blank=True,
                       related_name='livres',
                       verbose_name='Catégorie'
                   )
    annee        = models.PositiveIntegerField('Année de publication', null=True, blank=True)
    editeur      = models.CharField('Éditeur', max_length=150, blank=True)
    description  = models.TextField('Description', blank=True)
    etat         = models.CharField('État', max_length=20, choices=ETAT_CHOICES, default='disponible')
    couverture   = models.ImageField('Couverture', upload_to='livres/', blank=True, null=True)
    date_ajout   = models.DateTimeField('Date d\'ajout', auto_now_add=True)
    date_modif   = models.DateTimeField('Dernière modification', auto_now=True)

    class Meta:
        ordering = ['titre']
        verbose_name = 'Livre'
        verbose_name_plural = 'Livres'

    def __str__(self):
        return f"{self.titre} — {self.auteur}"

    def get_absolute_url(self):
        return reverse('bibliotheque:detail', kwargs={'pk': self.pk})

    @property
    def etat_badge(self):
        """Retourne la classe Bootstrap selon l'état"""
        mapping = {
            'disponible': 'success',
            'emprunte':   'danger',
            'reserve':    'warning',
        }
        return mapping.get(self.etat, 'secondary')
