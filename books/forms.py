from django import forms
from captcha.fields import CaptchaField
from .models import Book, Emprunt, Evaluation, Commentaire
from datetime import date, timedelta

class AddBookForm(forms.ModelForm):
    """Formulaire d'ajout de livre avec CAPTCHA"""
    captcha = CaptchaField(label='Vérification de sécurité')
    
    class Meta:
        model = Book
        fields = ['titre', 'auteur', 'date_publication', 'isbn', 'description', 'photo_url']
        labels = {
            'titre': 'Titre',
            'auteur': 'Auteur',
            'date_publication': 'Date de publication',
            'isbn': 'ISBN',
            'description': 'Description',
            'photo_url': 'URL de l\'image',
        }
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control'}),
            'auteur': forms.TextInput(attrs={'class': 'form-control'}),
            'date_publication': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'photo_url': forms.URLInput(attrs={'class': 'form-control'}),
        }


class EditBookForm(forms.ModelForm):
    """Formulaire de modification de livre"""
    class Meta:
        model = Book
        fields = ['titre', 'auteur', 'date_publication', 'isbn', 'description', 'photo_url', 'statut']
        labels = {
            'titre': 'Titre',
            'auteur': 'Auteur',
            'date_publication': 'Date de publication',
            'isbn': 'ISBN',
            'description': 'Description',
            'photo_url': 'URL de l\'image',
            'statut': 'Statut',
        }
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control'}),
            'auteur': forms.TextInput(attrs={'class': 'form-control'}),
            'date_publication': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'photo_url': forms.URLInput(attrs={'class': 'form-control'}),
            'statut': forms.Select(attrs={'class': 'form-control'}),
        }


class EmpruntForm(forms.ModelForm):
    """Formulaire pour emprunter un livre"""
    class Meta:
        model = Emprunt
        fields = ['date_retour_prevue']
        labels = {
            'date_retour_prevue': 'Date de retour prévue',
        }
        widgets = {
            'date_retour_prevue': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
    
    def clean_date_retour_prevue(self):
        date_retour = self.cleaned_data.get('date_retour_prevue')
        if date_retour:
            today = date.today()
            max_date = today + timedelta(days=30)
            if date_retour > max_date:
                raise forms.ValidationError('La date de retour ne peut pas dépasser 30 jours à partir d\'aujourd\'hui.')
            if date_retour < today:
                raise forms.ValidationError('La date de retour ne peut pas être dans le passé.')
        return date_retour


class EvaluationForm(forms.ModelForm):
    """Formulaire pour évaluer un livre"""
    class Meta:
        model = Evaluation
        fields = ['note']
        labels = {
            'note': 'Note (1-5)',
        }
        widgets = {
            'note': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 5}),
        }


class CommentaireForm(forms.ModelForm):
    """Formulaire pour commenter un livre"""
    class Meta:
        model = Commentaire
        fields = ['contenu']
        labels = {
            'contenu': 'Votre commentaire',
        }
        widgets = {
            'contenu': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }