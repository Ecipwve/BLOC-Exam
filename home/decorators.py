from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages

def admin_required(view_func):
    """
    Décorateur pour restreindre l'accès aux administrateurs uniquement
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Vous devez être connecté pour accéder à cette page.')
            return redirect('login')
        
        if not request.user.is_admin():
            messages.error(request, 'Accès refusé. Cette page est réservée aux administrateurs.')
            return redirect('home')
        
        return view_func(request, *args, **kwargs)
    return _wrapped_view


def user_required(view_func):
    """
    Décorateur pour restreindre l'accès aux utilisateurs authentifiés
    """
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, 'Vous devez être connecté pour accéder à cette page.')
            return redirect('login')
        
        return view_func(request, *args, **kwargs)
    return _wrapped_view

