# 🎓 Gestion des Clubs Étudiants — Django

Projet Django pour la gestion des clubs étudiants (Séance 2 : CRUD Clubs + Membres).

---

## 📁 Structure du projet

```
clubs_project/
├── clubs_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── clubs/
│   ├── models.py          ← Club, Membre, Activite
│   ├── views.py           ← CRUD clubs + membres
│   ├── forms.py           ← Formulaires avec validation
│   ├── urls.py            ← Routes URL
│   ├── admin.py           ← Interface admin
│   └── templates/clubs/
│       ├── base.html
│       ├── club_list.html
│       ├── club_detail.html
│       ├── club_form.html
│       ├── club_confirm_delete.html
│       ├── membre_list.html
│       ├── membre_form.html
│       └── membre_confirm_delete.html
├── db.sqlite3             ← Créé automatiquement
└── manage.py
```

---

## 🚀 Installation et lancement

### 1. Créer l'environnement virtuel
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# ou
source venv/bin/activate     # Mac/Linux
```

### 2. Installer Django
```bash
pip install django
```

### 3. Appliquer les migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Créer un superutilisateur (pour l'admin)
```bash
python manage.py createsuperuser
```

### 5. Lancer le serveur
```bash
python manage.py runserver
```

### 6. Ouvrir dans le navigateur
- Application : http://127.0.0.1:8000/
- Admin Django : http://127.0.0.1:8000/admin/

---

## ✅ Fonctionnalités implémentées (Séance 2)

### Clubs (CRUD complet)
| Action | URL |
|--------|-----|
| Liste des clubs | `/` |
| Détail d'un club | `/clubs/<id>/` |
| Créer un club | `/clubs/nouveau/` |
| Modifier un club | `/clubs/<id>/modifier/` |
| Supprimer un club | `/clubs/<id>/supprimer/` |

### Membres (CRUD complet)
| Action | URL |
|--------|-----|
| Liste des membres | `/membres/` |
| Inscrire un membre | `/membres/nouveau/` |
| Modifier un membre | `/membres/<id>/modifier/` |
| Supprimer un membre | `/membres/<id>/supprimer/` |
| Filtrer par club | `/membres/?club=<id>` |

### Contrainte d'unicité
Un étudiant (email) ne peut pas s'inscrire deux fois dans le même club.
Un message d'erreur clair est affiché si la règle est violée.
