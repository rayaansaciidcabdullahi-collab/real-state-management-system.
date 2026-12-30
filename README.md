# Real Estate Management System

A beginner-friendly Django project for managing properties, clients, rental payments and inquiries.

## Features
- Dashboard with summary counts
- Add, view, edit and delete properties
- Add, view, edit and delete clients
- Record and review rent payments
- Record and review property inquiries
- Search properties
- Django admin panel

## Setup (Windows)
1. Install Python 3.10 or newer.
2. Extract this ZIP.
3. Open a terminal in this folder.
4. Run:
   ```bash
   py -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   py manage.py migrate
   py manage.py createsuperuser
   py manage.py runserver
   ```
5. Open http://127.0.0.1:8000/

## Admin
Open http://127.0.0.1:8000/admin/ and sign in with the superuser created above.

This is a learning/demo project. Before commercial deployment, add proper user roles, production security settings, backups, testing and privacy/legal controls.
