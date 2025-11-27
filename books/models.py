from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone
from datetime import timedelta

User = get_user_model()

class Book(models.Model):
    """Modèle pour représenter un livre dans la librairie"""
    STATUT_CHOICES = [
        ('disponible', 'Disponible'),
        ('emprunté', 'Emprunté'),
    ]
    
    titre = models.CharField(max_length=255, verbose_name='Titre')
    auteur = models.CharField(max_length=255, verbose_name='Auteur')
    date_publication = models.DateField(verbose_name='Date de publication')
    isbn = models.CharField(max_length=13, unique=True, verbose_name='ISBN')
    description = models.TextField(verbose_name='Description')
    statut = models.CharField(
        max_length=10,
        choices=STATUT_CHOICES,
        default='disponible',
        verbose_name='Statut'
    )
    photo_url = models.URLField(max_length=255, verbose_name='URL de l\'image')
    date_creation = models.DateTimeField(auto_now_add=True, verbose_name='Date de création')
    date_modification = models.DateTimeField(auto_now=True, verbose_name='Date de modification')
    
    class Meta:
        verbose_name = 'Livre'
        verbose_name_plural = 'Livres'
        ordering = ['-date_creation']
    
    def __str__(self):
        return f"{self.titre} - {self.auteur}"
    
    def is_available(self):
        """Vérifie si le livre est disponible à l'emprunt"""
        return self.statut == 'disponible'


class Emprunt(models.Model):
    """Modèle pour représenter un emprunt de livre"""
    id_emprunt = models.AutoField(primary_key=True, verbose_name='ID Emprunt')
    id_utilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='emprunts',
        verbose_name='Utilisateur'
    )
    id_livre = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='emprunts',
        verbose_name='Livre'
    )
    date_emprunt = models.DateField(auto_now_add=True, verbose_name='Date d\'emprunt')
    date_retour_prevue = models.DateField(verbose_name='Date de retour prévue')
    date_retour_effective = models.DateField(
        null=True,
        blank=True,
        verbose_name='Date de retour effective'
    )
    
    class Meta:
        verbose_name = 'Emprunt'
        verbose_name_plural = 'Emprunts'
        ordering = ['-date_emprunt']
    
    def __str__(self):
        return f"{self.id_utilisateur.first_name} {self.id_utilisateur.last_name} - {self.id_livre.titre}"
    
    def is_overdue(self):
        """Vérifie si l'emprunt dépasse 30 jours"""
        if self.date_retour_effective:
            return False
        today = timezone.now().date()
        days_borrowed = (today - self.date_emprunt).days
        return days_borrowed > 30
    
    def days_remaining(self):
        """Retourne le nombre de jours restants avant la date de retour prévue"""
        if self.date_retour_effective:
            return 0
        today = timezone.now().date()
        remaining = (self.date_retour_effective - today).days if self.date_retour_effective else (self.date_retour_prevue - today).days
        return max(0, remaining)
    
    def save(self, *args, **kwargs):
        """Override save pour mettre à jour le statut du livre"""
        is_new = self.pk is None
        super().save(*args, **kwargs)
        
        # Mettre à jour le statut du livre
        if self.date_retour_effective:
            # Livre retourné
            if self.id_livre.statut != 'disponible':
                self.id_livre.statut = 'disponible'
                self.id_livre.save(update_fields=['statut'])
        else:
            # Livre emprunté
            if self.id_livre.statut != 'emprunté':
                self.id_livre.statut = 'emprunté'
                self.id_livre.save(update_fields=['statut'])


class Evaluation(models.Model):
    """Modèle pour les évaluations (notes) des livres par les utilisateurs"""
    livre = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='evaluations',
        verbose_name='Livre'
    )
    utilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='evaluations',
        verbose_name='Utilisateur'
    )
    note = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        verbose_name='Note'
    )
    date_creation = models.DateTimeField(auto_now_add=True, verbose_name='Date de création')
    
    class Meta:
        verbose_name = 'Évaluation'
        verbose_name_plural = 'Évaluations'
        unique_together = ['livre', 'utilisateur']  # Un utilisateur ne peut noter qu'une fois
        ordering = ['-date_creation']
    
    def __str__(self):
        return f"{self.utilisateur.first_name} - {self.livre.titre} : {self.note}/5"


class Commentaire(models.Model):
    """Modèle pour les commentaires des utilisateurs sur les livres"""
    livre = models.ForeignKey(
        Book,
        on_delete=models.CASCADE,
        related_name='commentaires',
        verbose_name='Livre'
    )
    utilisateur = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='commentaires',
        verbose_name='Utilisateur'
    )
    contenu = models.TextField(verbose_name='Contenu')
    date_creation = models.DateTimeField(auto_now_add=True, verbose_name='Date de création')
    date_modification = models.DateTimeField(auto_now=True, verbose_name='Date de modification')
    
    class Meta:
        verbose_name = 'Commentaire'
        verbose_name_plural = 'Commentaires'
        ordering = ['-date_creation']
    
    def __str__(self):
        return f"{self.utilisateur.first_name} - {self.livre.titre}"