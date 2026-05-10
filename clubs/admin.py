from django.contrib import admin
from .models import Club, Membre, Activite


@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ['nom', 'categorie', 'date_creation', 'nombre_membres']
    list_filter = ['categorie']
    search_fields = ['nom', 'description']

    def nombre_membres(self, obj):
        return obj.membres.count()
    nombre_membres.short_description = 'Nb membres'


@admin.register(Membre)
class MembreAdmin(admin.ModelAdmin):
    list_display = ['nom', 'prenom', 'email', 'club', 'date_inscription']
    list_filter = ['club']
    search_fields = ['nom', 'prenom', 'email']


@admin.register(Activite)
class ActiviteAdmin(admin.ModelAdmin):
    list_display = ['titre', 'club', 'date', 'lieu']
    list_filter = ['club', 'date']
    search_fields = ['titre']
