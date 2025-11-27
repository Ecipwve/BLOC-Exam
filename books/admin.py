from django.contrib import admin
from .models import Book, Emprunt, Evaluation, Commentaire

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('titre', 'auteur', 'isbn', 'statut', 'date_creation')
    list_filter = ('statut', 'date_creation')
    search_fields = ('titre', 'auteur', 'isbn')
    ordering = ('-date_creation',)

@admin.register(Emprunt)
class EmpruntAdmin(admin.ModelAdmin):
    list_display = ('id_emprunt', 'id_utilisateur', 'id_livre', 'date_emprunt', 'date_retour_prevue', 'date_retour_effective', 'is_overdue_display')
    list_filter = ('date_emprunt', 'date_retour_effective')
    search_fields = ('id_utilisateur__first_name', 'id_utilisateur__last_name', 'id_livre__titre')
    ordering = ('-date_emprunt',)
    
    def is_overdue_display(self, obj):
        if obj.is_overdue():
            return "⚠️ En retard"
        return "✓ OK"
    is_overdue_display.short_description = 'Statut'

@admin.register(Evaluation)
class EvaluationAdmin(admin.ModelAdmin):
    list_display = ('livre', 'utilisateur', 'note', 'date_creation')
    list_filter = ('note', 'date_creation')
    search_fields = ('livre__titre', 'utilisateur__first_name', 'utilisateur__last_name')
    ordering = ('-date_creation',)

@admin.register(Commentaire)
class CommentaireAdmin(admin.ModelAdmin):
    list_display = ('livre', 'utilisateur', 'date_creation')
    list_filter = ('date_creation',)
    search_fields = ('livre__titre', 'utilisateur__first_name', 'utilisateur__last_name', 'contenu')
    ordering = ('-date_creation',)
