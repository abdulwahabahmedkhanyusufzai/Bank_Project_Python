@echo off
start "Django Server" cmd /k "python manage.py runserver"
cd frontend
start "Vite Server" cmd /k "npm run dev"
