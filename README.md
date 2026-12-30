# Haven Hotel Booking System

Django + Python hotel booking project.

## Run on Windows
1. Install Python and VS Code.
2. Open this folder in VS Code, then open Terminal.
3. Run:

```bash
py -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

4. Open http://127.0.0.1:8000/
5. Open http://127.0.0.1:8000/admin/ to add rooms and manage bookings.

## GitHub
Extract this ZIP first. In the extracted project folder run:

```bash
git init
git add .
git commit -m "Add hotel booking system"
git branch -M main
git remote add origin https://github.com/rayaansaciidcabdullahi-collab/django-project.git
git push -u origin main
```
