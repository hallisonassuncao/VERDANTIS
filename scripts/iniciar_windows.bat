@echo off
cd /d "%~dp0.."
if not exist .venv (
  py -m venv .venv
)
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
if not exist .env copy .env.example .env
python manage.py makemigrations core
python manage.py migrate
echo.
echo VERDANTIS pronto. Acesse http://127.0.0.1:8000/
python manage.py runserver
pause
