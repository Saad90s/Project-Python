"""
URL Configuration du projet Gestion des Clubs Étudiants
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('clubs.urls')),
]
