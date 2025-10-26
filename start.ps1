# Start script for local development (PowerShell)
# Sets USE_SQLITE so the project uses local sqlite, makes migrations and runs the dev server.

$Env:USE_SQLITE = '1'

# Activate venv python explicitly
$python = "C:/Users/hp/OneDrive/Desktop/FTC/.venv/Scripts/python.exe"
$manage = "C:/Users/hp/OneDrive/Desktop/FTC/FTC/manage.py"

Write-Output "Running makemigrations..."
& $python $manage makemigrations

Write-Output "Applying migrations..."
& $python $manage migrate

Write-Output "Starting development server at http://127.0.0.1:8000/"
& $python $manage runserver 127.0.0.1:8000
