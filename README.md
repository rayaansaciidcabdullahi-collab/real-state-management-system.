# PrimeEstate Real Estate Management System

Django starter project for real-estate agencies.

Features: dashboard, property listings, property images, customer records, rental payments, inquiries, search, and Django admin.

## Windows setup
1. Extract the ZIP.
2. Open Terminal in this folder.
3. Run:
   py -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   py manage.py migrate
   py manage.py createsuperuser
   py manage.py runserver
4. Visit http://127.0.0.1:8000/ (admin: /admin/).

This is a demonstration starter. Before real commercial use, add production security, role permissions, audit logs, backups, privacy controls, and professional testing.
