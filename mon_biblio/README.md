# 📚 BiblioApp — Projet Django
**Gestion de Bibliothèque** | 3ème Génie Informatique | Dr. Sghaier Amra

---

## ✅ Fonctionnalités implémentées

### Obligatoires
- ✅ CRUD complet sur les **Livres** (Ajouter, Afficher, Modifier, Supprimer)
- ✅ Base de données SQLite3
- ✅ Templates Django (MVT)
- ✅ Environnement virtuel (venv)

### Bonus (+10 pts possibles)
| Option | Points | Implémenté |
|--------|--------|-----------|
| Page d'accueil esthétique (Dashboard) | +1 | ✅ |
| Système d'authentification login/logout | +2 | ✅ |
| 2 tables avec relation (Livre ↔ Catégorie) | +2 | ✅ |
| Recherche dans la base de données | +1 | ✅ |
| Framework CSS Bootstrap 5 | +1 | ✅ |
| Pagination des résultats | +1 | ✅ |
| Upload d'images (couvertures) | +2 | ✅ |
| Interface responsive | +1 | ✅ |

---

## 🚀 Lancement du projet (3 étapes)

### Étape 1 — Préparer l'environnement
```bash
# Entrer dans le dossier
cd mon_biblio

# Créer l'environnement virtuel
python -m venv .venv

# Activer (Windows)
.venv\Scripts\activate

# Activer (Mac/Linux)
source .venv/bin/activate

# Installer les dépendances
pip install django pillow
```

### Étape 2 — Initialiser la base de données
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
# Username: admin
# Email: admin@example.com
# Password: admin123
```

### Étape 3 — Lancer le serveur
```bash
python manage.py runserver
```
Ouvrir : **http://127.0.0.1:8000**

---

## 📁 Structure du projet
```
mon_biblio/
├── .venv/                     # Environnement virtuel
├── bibliotheque/              # Application principale
│   ├── migrations/            # Migrations DB
│   ├── templates/bibliotheque/
│   │   ├── base.html          # Template de base (sidebar + topbar)
│   │   ├── connexion.html     # Page de connexion
│   │   ├── accueil.html       # Tableau de bord
│   │   ├── livre_list.html    # Liste + recherche + filtres
│   │   ├── livre_form.html    # Formulaire ajout/modification
│   │   ├── livre_detail.html  # Détail d'un livre
│   │   ├── livre_confirm_delete.html
│   │   ├── categorie_list.html
│   │   ├── categorie_form.html
│   │   └── categorie_confirm_delete.html
│   ├── models.py              # Modèles Livre + Categorie
│   ├── views.py               # Vues (CBV)
│   ├── urls.py                # URLs de l'application
│   ├── admin.py               # Interface admin
│   └── apps.py
├── gestbiblio/                # Configuration projet
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── media/                     # Images uploadées
├── manage.py
└── README.md
```

---

## 🔗 URLs disponibles
| URL | Description |
|-----|-------------|
| `/` | Tableau de bord |
| `/connexion/` | Login |
| `/livres/` | Liste des livres |
| `/livres/ajouter/` | Ajouter un livre |
| `/livres/<id>/` | Détail d'un livre |
| `/livres/<id>/modifier/` | Modifier un livre |
| `/livres/<id>/supprimer/` | Supprimer un livre |
| `/categories/` | Liste des catégories |
| `/admin/` | Interface d'administration Django |
