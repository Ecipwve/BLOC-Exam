from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import RegistrationForm, ProfileUpdateForm, PasswordChangeForm
from .decorators import user_required
from books.models import Book

User = get_user_model()

def home_view(request):
    # Utiliser l'ORM Django pour compter les livres et utilisateurs
    books_count = Book.objects.count()
    users_count = User.objects.count()
    
    context = {
        'books_count': books_count,
        'users_count': users_count,
    }
    
    return render(request, 'home.html', context)


def register_view(request):
    """
    Vue pour l'inscription d'un nouvel utilisateur
    """
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'Inscription réussie ! Bienvenue {user.first_name} {user.last_name}.')
            return redirect('login')
        else:
            messages.error(request, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        form = RegistrationForm()
    
    return render(request, 'register.html', {'form': form})


@user_required
def profile_view(request):
    """
    Vue pour afficher le profil de l'utilisateur connecté avec alertes d'emprunts
    """
    from books.models import Emprunt
    
    user = request.user
    emprunts_actifs = Emprunt.objects.filter(
        id_utilisateur=user,
        date_retour_effective__isnull=True
    )
    emprunts_retard = [e for e in emprunts_actifs if e.is_overdue()]
    
    context = {
        'user': user,
        'emprunts_actifs': emprunts_actifs,
        'emprunts_retard': emprunts_retard,
    }
    return render(request, 'profile.html', context)


@user_required
def edit_profile_view(request):
    """
    Vue pour modifier le profil de l'utilisateur connecté
    """
    user = request.user
    
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Votre profil a été mis à jour avec succès.')
            return redirect('profile')
        else:
            messages.error(request, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        form = ProfileUpdateForm(instance=user)
    
    return render(request, 'edit_profile.html', {'form': form})


@user_required
def change_password_view(request):
    """
    Vue pour changer le mot de passe de l'utilisateur connecté
    """
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = request.user
            user.set_password(form.cleaned_data['new_password'])
            user.save()
            messages.success(request, 'Votre mot de passe a été modifié avec succès.')
            return redirect('profile')
        else:
            messages.error(request, 'Veuillez corriger les erreurs ci-dessous.')
    else:
        form = PasswordChangeForm(request.user)
    
    return render(request, 'change_password.html', {'form': form})
