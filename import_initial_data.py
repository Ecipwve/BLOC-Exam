"""
Script pour importer les données initiales dans SQLite
À exécuter après les migrations Django
"""
import os
import django
from django.db import connection

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'librairie.settings')
django.setup()

def import_initial_data():
    """Importe les données initiales depuis le fichier SQL"""
    
    with connection.cursor() as cursor:
        # Créer la table livres si elle n'existe pas déjà
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS livres (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titre TEXT NOT NULL,
                auteur TEXT NOT NULL,
                date_publication DATE NOT NULL,
                isbn TEXT NOT NULL,
                description TEXT NOT NULL,
                statut TEXT NOT NULL DEFAULT 'disponible',
                photo_url TEXT NOT NULL
            )
        """)
        
        # Vérifier si des données existent déjà
        cursor.execute("SELECT COUNT(*) FROM livres")
        count = cursor.fetchone()[0]
        
        if count > 0:
            print(f"La table livres contient déjà {count} enregistrement(s).")
            response = input("Voulez-vous continuer et ajouter les données initiales ? (o/n): ")
            if response.lower() != 'o':
                print("Import annulé.")
                return
        
        # Insérer les données initiales
        livres_data = [
            (1, 'Developpement Web mobile avec HTML, CSS et JavaScript Pour les Nuls', 
             'William HARREL', '2023-11-09', 'DHIDZH1374R', 
             'Un livre indispensable à tous les concepteurs ou développeurs de sites Web pour iPhone, iPad, smartphones et tablettes ! Ce livre est destiné aux développeurs qui veulent créer un site Internet destiné aux plate-formes mobiles en adoptant les standard du Web que sont HTML, XHTML, les CSS et JavaScript.', 
             'emprunté', 
             'https://cdn.cultura.com/cdn-cgi/image/width=180/media/pim/82_metadata-image-20983225.jpeg'),
            (4, 'PHP et MySql pour les Nuls', 
             'Janet VALADE', '2023-11-14', '23R32R2R4', 
             'Le livre best-seller sur PHP & MySQL ! Avec cette 5e édition de PHP et MySQL pour les Nuls, vous verrez qu\'il n\'est plus nécessaire d\'être un as de la programmation pour développer des sites Web dynamiques et interactifs.', 
             'disponible', 
             'https://cdn.cultura.com/cdn-cgi/image/width=830/media/pim/66_metadata-image-20983256.jpeg'),
        ]
        
        for livre in livres_data:
            try:
                cursor.execute("""
                    INSERT OR IGNORE INTO livres 
                    (id, titre, auteur, date_publication, isbn, description, statut, photo_url) 
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, [livre[0], livre[1], livre[2], livre[3], livre[4], livre[5], livre[6], livre[7]])
            except Exception as e:
                print(f"Erreur lors de l'insertion du livre {livre[0]}: {e}")
        
        print("Données initiales importées avec succès!")
        print("Vous pouvez maintenant créer les utilisateurs avec:")
        print("  python create_users.py")
        print("  ou")
        print("  python manage.py createsuperuser")

if __name__ == '__main__':
    import_initial_data()

