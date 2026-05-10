from django.db import models


class Club(models.Model):
    CATEGORIE_CHOICES = [
        ('sport', 'Sport'),
        ('culture', 'Culture'),
        ('science', 'Science'),
        ('art', 'Art'),
        ('autre', 'Autre'),
    ]

    nom = models.CharField(max_length=100)
    description = models.TextField()
    categorie = models.CharField(max_length=20, choices=CATEGORIE_CHOICES, default='autre')
    date_creation = models.DateField()

    def __str__(self):
        return self.nom

    class Meta:
        ordering = ['nom']
        verbose_name = 'Club'
        verbose_name_plural = 'Clubs'


class Membre(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField()
    date_inscription = models.DateField(auto_now_add=True)
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='membres')

    def __str__(self):
        return f"{self.prenom} {self.nom}"

    class Meta:
        # Contrainte d'unicité : un étudiant ne peut pas s'inscrire deux fois dans le même club
        unique_together = ('email', 'club')
        ordering = ['nom']


class Activite(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateField()
    lieu = models.CharField(max_length=200)
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name='activites')

    def __str__(self):
        return self.titre

    class Meta:
        ordering = ['date']
