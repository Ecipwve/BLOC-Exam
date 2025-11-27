from django.urls import path
from .views import (
    home_view,
    register_view,
    profile_view,
    edit_profile_view,
    change_password_view
)

urlpatterns = [
    path('', home_view, name='home'),
    path('register/', register_view, name='register'),
    path('profile/', profile_view, name='profile'),
    path('profile/edit/', edit_profile_view, name='edit_profile'),
    path('profile/change-password/', change_password_view, name='change_password'),
]
