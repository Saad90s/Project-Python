from django import forms
from .models import Club, Membre, Activite


class ClubForm(forms.ModelForm):
    class Meta:
        model = Club
        fields = ['nom', 'description', 'categorie', 'date_creation']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom du club'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Description du club'
            }),
            'categorie': forms.Select(attrs={
                'class': 'form-select'
            }),
            'date_creation': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
        labels = {
            'nom': 'Nom du club',
            'description': 'Description',
            'categorie': 'Catégorie',
            'date_creation': 'Date de création',
        }


class MembreForm(forms.ModelForm):
    class Meta:
        model = Membre
        fields = ['nom', 'prenom', 'email', 'club']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Prénom'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'club': forms.Select(attrs={'class': 'form-select'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        club = cleaned_data.get('club')
        instance = getattr(self, 'instance', None)

        if email and club:
            qs = Membre.objects.filter(email=email, club=club)
            if instance and instance.pk:
                qs = qs.exclude(pk=instance.pk)
            if qs.exists():
                raise forms.ValidationError(
                    "⚠️ Cet étudiant est déjà inscrit dans ce club !!"
                )
        return cleaned_data


class ActiviteForm(forms.ModelForm):
    class Meta:
        model = Activite
        fields = ['titre', 'description', 'date', 'lieu', 'club']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'lieu': forms.TextInput(attrs={'class': 'form-control'}),
            'club': forms.Select(attrs={'class': 'form-select'}),
        }
