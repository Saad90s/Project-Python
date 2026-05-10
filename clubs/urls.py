from django.urls import path
from . import views

urlpatterns = [
    # ── Clubs ──────────────────────────────────────
    path('', views.club_list, name='club_list'),
    path('clubs/nouveau/', views.club_create, name='club_create'),
    path('clubs/<int:pk>/', views.club_detail, name='club_detail'),
    path('clubs/<int:pk>/modifier/', views.club_update, name='club_update'),
    path('clubs/<int:pk>/supprimer/', views.club_delete, name='club_delete'),

    # ── Membres ────────────────────────────────────
    path('membres/', views.membre_list, name='membre_list'),
    path('membres/nouveau/', views.membre_create, name='membre_create'),
    path('membres/<int:pk>/modifier/', views.membre_update, name='membre_update'),
    path('membres/<int:pk>/supprimer/', views.membre_delete, name='membre_delete'),
]
