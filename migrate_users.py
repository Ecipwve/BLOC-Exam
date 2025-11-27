"""
Script pour migrer les utilisateurs existants vers le nouveau modèle CustomUser
À exécuter après avoir créé les migrations et avant de les appliquer
"""
import os
import django
from django.contrib.auth import get_user_model

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'librairie.settings')
django.setup()

User = get_user_model()

def migrate_existing_users():
    """
    Migre les utilisateurs existants en leur assignant un rôle approprié
    """
    users = User.objects.all()
    migrated_count = 0
    
    for user in users:
        # Si l'utilisateur n'a pas de rôle défini, lui en assigner un
        if not hasattr(user, 'role') or not user.role:
            if user.is_superuser or user.is_staff:
                user.role = 'admin'
            else:
                user.role = 'user'
            user.save()
            migrated_count += 1
            print(f"✓ Utilisateur migré : {user.email} -> Rôle: {user.role}")
    
    if migrated_count == 0:
        print("Aucun utilisateur à migrer.")
    else:
        print(f"\n{migrated_count} utilisateur(s) migré(s) avec succès!")

if __name__ == '__main__':
    try:
        migrate_existing_users()
    except Exception as e:
        print(f"Erreur lors de la migration : {e}")
        print("Assurez-vous d'avoir exécuté les migrations Django d'abord.")

