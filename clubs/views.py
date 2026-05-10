from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Club, Membre, Activite
from .forms import ClubForm, MembreForm, ActiviteForm


# ─────────────────────────────────────────────
#  CLUBS – CRUD COMPLET
# ─────────────────────────────────────────────

def club_list(request):
    """Afficher la liste de tous les clubs"""
    clubs = Club.objects.all()
    return render(request, 'clubs/club_list.html', {'clubs': clubs})


def club_detail(request, pk):
    """Afficher les détails d'un club (membres + activités)"""
    club = get_object_or_404(Club, pk=pk)
    membres = club.membres.all()
    activites = club.activites.all()
    return render(request, 'clubs/club_detail.html', {
        'club': club,
        'membres': membres,
        'activites': activites,
    })


def club_create(request):
    """Ajouter un nouveau club"""
    if request.method == 'POST':
        form = ClubForm(request.POST)
        if form.is_valid():
            club = form.save()
            messages.success(request, f'✅ Le club "{club.nom}" a été créé avec succès !')
            return redirect('club_list')
    else:
        form = ClubForm()
    return render(request, 'clubs/club_form.html', {'form': form, 'action': 'Créer'})


def club_update(request, pk):
    """Modifier un club existant"""
    club = get_object_or_404(Club, pk=pk)
    if request.method == 'POST':
        form = ClubForm(request.POST, instance=club)
        if form.is_valid():
            form.save()
            messages.success(request, f'✅ Le club "{club.nom}" a été modifié avec succès !')
            return redirect('club_list')
    else:
        form = ClubForm(instance=club)
    return render(request, 'clubs/club_form.html', {'form': form, 'action': 'Modifier', 'club': club})


def club_delete(request, pk):
    """Supprimer un club"""
    club = get_object_or_404(Club, pk=pk)
    if request.method == 'POST':
        nom = club.nom
        club.delete()
        messages.success(request, f'🗑️ Le club "{nom}" a été supprimé.')
        return redirect('club_list')
    return render(request, 'clubs/club_confirm_delete.html', {'club': club})

