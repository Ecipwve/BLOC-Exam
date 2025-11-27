# Guide d'installation - Application Librairie Django

## Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)
- **SQLite est intégré à Python** - aucune installation supplémentaire nécessaire !

## Installation en local (Windows)

### 1. Créer l'environnement virtuel

Ouvrez PowerShell ou l'invite de commande dans le dossier du projet et exécutez :

```powershell
python -m venv myenv
```

### 2. Activer l'environnement virtuel

**Sur PowerShell :**
```powershell
.\myenv\Scripts\Activate.ps1
```

**Sur l'invite de commande (cmd) :**
```cmd
myenv\Scripts\activate.bat
```

Une fois activé, vous devriez voir `(myenv)` au début de votre ligne de commande.

### 3. Installer les dépendances

Avec l'environnement virtuel activé, installez les packages requis.

**Option A : Utiliser le script d'installation (recommandé sur Windows)**
```powershell
.\install_requirements.ps1
```

**Option B : Installation manuelle**
Si vous rencontrez une erreur avec `cffi` nécessitant Microsoft Visual C++, installez d'abord les packages qui nécessitent une compilation avec des wheels précompilés :
```powershell
python -m pip install --upgrade pip
python -m pip install --only-binary :all: cffi cryptography
pip install -r requirements.txt
```

**Option C : Installation standard**
```powershell
pip install -r requirements.txt
```

### 4. Vérifier l'installation de Django (optionnel)

Pour vérifier que Django est correctement installé :

```powershell
python
```

Puis dans l'interpréteur Python :
```python
>>> import django
>>> print(django.get_version())
>>> exit()
```

### 5. Configuration de la base de données (SQLite)

**Bonne nouvelle :** Le projet utilise maintenant **SQLite**, qui est intégré à Python ! Aucune installation supplémentaire n'est nécessaire.

La base de données sera créée automatiquement lors des migrations Django.

### 6. Appliquer les migrations Django et importer les données initiales

Avec l'environnement virtuel activé :

```powershell
# Créer les tables de la base de données
python manage.py migrate

# Importer les données initiales (livres)
python import_initial_data.py

# Créer les utilisateurs de test (john@smith.com et marc@lord.com)
python create_users.py
```

**Note :** Si vous préférez créer vos propres utilisateurs, vous pouvez utiliser :
```powershell
python manage.py createsuperuser
```

### 7. Lancer le serveur de développement

```powershell
python manage.py runserver
```

Le serveur sera accessible à l'adresse : **http://localhost:8000**

## Connexion à l'application

Une fois le serveur lancé, vous pouvez vous connecter avec l'un des comptes suivants :

### Compte Administrateur
- **Email :** `john@smith.com`
- **Mot de passe :** `azerty`

### Compte Utilisateur
- **Email :** `marc@lord.com`
- **Mot de passe :** `azerty`

## Structure du projet

- `books/` - Application Django pour la gestion des livres
- `home/` - Application Django pour la page d'accueil
- `librairie/` - Configuration principale du projet Django
- `templates/` - Templates HTML
- `static/` - Fichiers statiques (CSS, JS, images)
- `sql/` - Scripts SQL pour la base de données

## Commandes utiles

### Créer un superutilisateur Django
```powershell
python manage.py createsuperuser
```

### Accéder au shell Django
```powershell
python manage.py shell
```

### Collecter les fichiers statiques (pour la production)
```powershell
python manage.py collectstatic
```

## Désactiver l'environnement virtuel

Pour quitter l'environnement virtuel, tapez simplement :
```powershell
deactivate
```

## Dépannage

### Erreur de base de données
- SQLite est intégré à Python, aucune configuration supplémentaire n'est nécessaire
- La base de données `db.sqlite3` sera créée automatiquement dans le dossier du projet
- Si vous avez des erreurs, supprimez `db.sqlite3` et relancez `python manage.py migrate`

### Erreur "ModuleNotFoundError: No module named 'pymysql'"
- **Solution :** Assurez-vous que l'environnement virtuel est activé (vous devriez voir `(myenv)` au début de votre ligne de commande)
- Si l'environnement virtuel n'est pas activé, activez-le :
  - PowerShell : `.\myenv\Scripts\Activate.ps1`
  - CMD : `myenv\Scripts\activate.bat`
- Ensuite, installez les dépendances : `pip install -r requirements.txt`
- Vérifiez l'installation : `pip list | findstr pymysql` (devrait afficher PyMySQL)

### Erreur "Microsoft Visual C++ 14.0 or greater is required" lors de l'installation de cffi
- **Solution rapide :** Utilisez le script d'installation fourni : `.\install_requirements.ps1`
- **Solution manuelle :** Installez d'abord cffi avec des wheels précompilés :
  ```powershell
  python -m pip install --only-binary :all: cffi cryptography
  pip install -r requirements.txt
  ```
- **Solution complète :** Installez Microsoft C++ Build Tools depuis [visualstudio.microsoft.com/visual-cpp-build-tools/](https://visualstudio.microsoft.com/visual-cpp-build-tools/) (nécessite plusieurs GB d'espace)

### Erreur lors de l'activation de l'environnement virtuel sur PowerShell
Si vous obtenez une erreur d'exécution de script, exécutez :
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```
