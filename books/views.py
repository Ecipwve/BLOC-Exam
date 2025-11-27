from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, HttpResponseForbidden
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import date, timedelta
from .forms import AddBookForm, EditBookForm, EmpruntForm, EvaluationForm, CommentaireForm
from .models import Book, Emprunt, Evaluation, Commentaire
from home.decorators import admin_required, user_required


def books_view(request):
    """Vue pour afficher la liste de tous les livres"""
    books = Book.objects.all()
    return render(request, 'books.html', {'books': books})


def book_detail_view(request, book_id):
    """Vue pour afficher les détails d'un livre avec évaluations et commentaires"""
    book = get_object_or_404(Book, pk=book_id)
    evaluations = Evaluation.objects.filter(livre=book)
    commentaires = Commentaire.objects.filter(livre=book)
    
    # Calculer la note moyenne
    if evaluations.exists():
        note_moyenne = sum(eval.note for eval in evaluations) / evaluations.count()
    else:
        note_moyenne = None
    
    # Vérifier si l'utilisateur a déjà emprunté ce livre
    user_emprunt = None
    if request.user.is_authenticated:
        user_emprunt = Emprunt.objects.filter(
            id_utilisateur=request.user,
            id_livre=book,
            date_retour_effective__isnull=True
        ).first()
    
    # Formulaires
    evaluation_form = None
    commentaire_form = None
    emprunt_form = None
    
    if request.user.is_authenticated:
        if request.method == 'POST':
            if 'evaluation' in request.POST:
                evaluation_form = EvaluationForm(request.POST)
                if evaluation_form.is_valid():
                    evaluation, created = Evaluation.objects.get_or_create(
                        livre=book,
                        utilisateur=request.user,
                        defaults={'note': evaluation_form.cleaned_data['note']}
                    )
                    if not created:
                        evaluation.note = evaluation_form.cleaned_data['note']
                        evaluation.save()
                    messages.success(request, 'Votre évaluation a été enregistrée.')
                    return redirect('book_detail', book_id=book_id)
            
            elif 'commentaire' in request.POST:
                commentaire_form = CommentaireForm(request.POST)
                if commentaire_form.is_valid():
                    commentaire = commentaire_form.save(commit=False)
                    commentaire.livre = book
                    commentaire.utilisateur = request.user
                    commentaire.save()
                    messages.success(request, 'Votre commentaire a été ajouté.')
                    return redirect('book_detail', book_id=book_id)
        else:
            evaluation_form = EvaluationForm()
            commentaire_form = CommentaireForm()
            if book.is_available() and not user_emprunt:
                emprunt_form = EmpruntForm()
    
    context = {
        'book': book,
        'evaluations': evaluations,
        'commentaires': commentaires,
        'note_moyenne': note_moyenne,
        'user_emprunt': user_emprunt,
        'evaluation_form': evaluation_form,
        'commentaire_form': commentaire_form,
        'emprunt_form': emprunt_form,
        'is_admin': request.user.is_authenticated and request.user.is_admin(),
    }
    return render(request, 'book_detail.html', context)


@admin_required
def delete_book_view(request, book_id):
    """Vue pour supprimer un livre (admin uniquement)"""
    book = get_object_or_404(Book, pk=book_id)
    
    if request.method == 'POST':
        book.delete()
        messages.success(request, f'Le livre "{book.titre}" a été supprimé avec succès.')
        return redirect('books')
    
    return render(request, 'delete_book_confirm.html', {'book': book})


@admin_required
def edit_book_view(request, book_id):
    """Vue pour modifier un livre (admin uniquement)"""
    book = get_object_or_404(Book, pk=book_id)
    
    if request.method == 'POST':
        form = EditBookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, 'Le livre a été modifié avec succès.')
            return redirect('book_detail', book_id=book_id)
        else:
            messages.error(request, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        form = EditBookForm(instance=book)
    
    return render(request, 'edit_book.html', {'form': form, 'book': book})


@admin_required
def add_book_view(request):
    """Vue pour ajouter un livre (admin uniquement) avec CAPTCHA"""
    if request.method == 'POST':
        form = AddBookForm(request.POST)
        if form.is_valid():
            book = form.save(commit=False)
            book.statut = 'disponible'
            book.save()
            messages.success(request, f'Le livre "{book.titre}" a été ajouté avec succès.')
            return redirect('book_detail', book_id=book.id)
        else:
            messages.error(request, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        form = AddBookForm()
    
    return render(request, 'add_book.html', {'form': form})


@user_required
def emprunter_livre_view(request, book_id):
    """Vue pour emprunter un livre"""
    book = get_object_or_404(Book, pk=book_id)
    
    if not book.is_available():
        messages.error(request, 'Ce livre n\'est pas disponible pour l\'emprunt.')
        return redirect('book_detail', book_id=book_id)
    
    # Vérifier si l'utilisateur a déjà emprunté ce livre
    emprunt_existant = Emprunt.objects.filter(
        id_utilisateur=request.user,
        id_livre=book,
        date_retour_effective__isnull=True
    ).exists()
    
    if emprunt_existant:
        messages.error(request, 'Vous avez déjà emprunté ce livre.')
        return redirect('book_detail', book_id=book_id)
    
    if request.method == 'POST':
        form = EmpruntForm(request.POST)
        if form.is_valid():
            emprunt = form.save(commit=False)
            emprunt.id_utilisateur = request.user
            emprunt.id_livre = book
            emprunt.save()
            messages.success(request, f'Vous avez emprunté "{book.titre}" avec succès.')
            return redirect('mes_emprunts')
        else:
            messages.error(request, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        # Définir la date de retour par défaut à 30 jours
        default_date = date.today() + timedelta(days=30)
        form = EmpruntForm(initial={'date_retour_prevue': default_date})
    
    return render(request, 'emprunter_livre.html', {'form': form, 'book': book})


@user_required
def retourner_livre_view(request, emprunt_id):
    """Vue pour retourner un livre"""
    emprunt = get_object_or_404(Emprunt, pk=emprunt_id, id_utilisateur=request.user)
    
    if emprunt.date_retour_effective:
        messages.error(request, 'Ce livre a déjà été retourné.')
        return redirect('mes_emprunts')
    
    if request.method == 'POST':
        emprunt.date_retour_effective = date.today()
        emprunt.save()
        messages.success(request, f'Le livre "{emprunt.id_livre.titre}" a été retourné avec succès.')
        return redirect('mes_emprunts')
    
    return render(request, 'retourner_livre_confirm.html', {'emprunt': emprunt})


@user_required
def mes_emprunts_view(request):
    """Vue pour afficher les emprunts de l'utilisateur connecté"""
    emprunts = Emprunt.objects.filter(id_utilisateur=request.user).order_by('-date_emprunt')
    emprunts_actifs = emprunts.filter(date_retour_effective__isnull=True)
    emprunts_retard = [e for e in emprunts_actifs if e.is_overdue()]
    
    context = {
        'emprunts': emprunts,
        'emprunts_actifs': emprunts_actifs,
        'emprunts_retard': emprunts_retard,
    }
    return render(request, 'mes_emprunts.html', context)