from django.urls import path
from .views import (
    books_view, 
    book_detail_view, 
    delete_book_view, 
    edit_book_view, 
    add_book_view,
    emprunter_livre_view,
    retourner_livre_view,
    mes_emprunts_view
)

urlpatterns = [
    path('', books_view, name='books'),
    path('<int:book_id>/', book_detail_view, name='book_detail'),
    path('<int:book_id>/delete/', delete_book_view, name='delete_book'),
    path('<int:book_id>/edit/', edit_book_view, name='edit_book'),
    path('<int:book_id>/emprunter/', emprunter_livre_view, name='emprunter_livre'),
    path('add/', add_book_view, name='add_book'),
    path('emprunts/', mes_emprunts_view, name='mes_emprunts'),
    path('emprunts/<int:emprunt_id>/retourner/', retourner_livre_view, name='retourner_livre'),
]
