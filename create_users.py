"""
Script pour créer les utilisateurs initiaux
À exécuter après les migrations Django
"""
import os
import django
from django.contrib.auth import get_user_model

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'librairie.settings')
django.setup()

User = get_user_model()

def create_initial_users():
    """Crée les utilisateurs initiaux mentionnés dans le README"""
    
    users_data = [
        {
            'email': 'john@smith.com',
            'password': 'azerty',
            'is_staff': True,
            'is_superuser': True,
            'first_name': 'John',
            'last_name': 'Smith'
        },
        {
            'email': 'marc@lord.com',
            'password': 'azerty',
            'is_staff': False,
            'is_superuser': False,
            'first_name': 'Marc',
            'last_name': 'Lord'
        }
    ]
    
    for user_data in users_data:
        email = user_data['email']
        
        # Vérifier si l'utilisateur existe déjà
        if User.objects.filter(email=email).exists():
            print(f"L'utilisateur {email} existe déjà. Ignoré.")
            continue
        
        # Créer l'utilisateur (email est utilisé comme USERNAME_FIELD)
        user = User.objects.create_user(
            email=email,
            password=user_data['password'],
            is_staff=user_data['is_staff'],
            is_superuser=user_data['is_superuser'],
            first_name=user_data.get('first_name', ''),
            last_name=user_data.get('last_name', '')
        )
        # Assigner le rôle approprié
        if user_data['is_staff'] or user_data['is_superuser']:
            user.role = 'admin'
        else:
            user.role = 'user'
        user.save()
        
        role = "Administrateur" if user_data['is_staff'] else "Utilisateur"
        print(f"[OK] Utilisateur cree : {email} ({role})")
    
    print("\nTous les utilisateurs ont ete crees avec succes!")
    print("\nVous pouvez maintenant vous connecter avec :")
    print("  - Admin : john@smith.com / azerty")
    print("  - User  : marc@lord.com / azerty")

if __name__ == '__main__':
    create_initial_users()

