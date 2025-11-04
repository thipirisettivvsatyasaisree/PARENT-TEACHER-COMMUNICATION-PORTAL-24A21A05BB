Parent-Teacher Communication Portal
===================================

Overview:
---------
This is a Django-based web application designed to enhance communication between parents and teachers.
It allows secure message exchange, announcements, and meeting scheduling.

Requirements:
-------------
• Python 3.10+
• Django 4.x
• Django REST Framework

Setup Instructions:
-------------------
1. Open terminal or command prompt.
2. Navigate to this folder.
3. Create a virtual environment:
   python -m venv venv
   source venv/bin/activate   (on Windows: venv\Scripts\activate)
4. Install dependencies:
   pip install django djangorestframework
5. Run migrations:
   python manage.py makemigrations
   python manage.py migrate
6. Create an admin user:
   python manage.py createsuperuser
7. Run the server:
   python manage.py runserver
8. Open browser at http://127.0.0.1:8000/api/

Default Structure:
------------------
Parent_Teacher_Communication_Portal_Project/
│
├── manage.py
├── school_portal/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── portal/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── __init__.py
│
└── Parent_Teacher_Communication_Portal_Presentation.pptx

Author:
-------
Developed by [Your Name]
