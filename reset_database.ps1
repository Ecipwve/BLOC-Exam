# Script pour réinitialiser la base de données avec le nouveau modèle CustomUser
# ATTENTION : Ce script supprime toutes les données existantes !

Write-Host "========================================" -ForegroundColor Yellow
Write-Host "Réinitialisation de la base de données" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Yellow
Write-Host ""

# Vérifier si la base de données existe
if (Test-Path "db.sqlite3") {
    Write-Host "Suppression de l'ancienne base de données..." -ForegroundColor Red
    Remove-Item "db.sqlite3" -Force
    Write-Host "✓ Base de données supprimée" -ForegroundColor Green
}

# Supprimer les fichiers de cache Python
if (Test-Path "__pycache__") {
    Remove-Item "__pycache__" -Recurse -Force
}

# Supprimer les caches dans les apps
$apps = @("home", "books", "librairie")
foreach ($app in $apps) {
    $cachePath = "$app\__pycache__"
    if (Test-Path $cachePath) {
        Remove-Item $cachePath -Recurse -Force
    }
}

Write-Host ""
Write-Host "Application des migrations..." -ForegroundColor Cyan
python manage.py migrate

Write-Host ""
Write-Host "Création des utilisateurs de test..." -ForegroundColor Cyan
python create_users.py

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "Réinitialisation terminée !" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Vous pouvez maintenant lancer le serveur avec :" -ForegroundColor Yellow
Write-Host "python manage.py runserver" -ForegroundColor Yellow

