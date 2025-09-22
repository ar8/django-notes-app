# django_notes

## Django commands
- create venv and activate: 
	- virtualenv -p /usr/local/bin/python3.12 venv
	- source venv/bin/activate
- install django
	- `pip install django`
	- `django-admin --version`
- create project 
	- `django-admin startproject <PROJECT_NAME>`

- FILES in /django_test_project/django_test_project
	- __init__.py 
	- asgi.py 
	- settings.py (config file) 
	- urls.py (like routing file) 
	-  wsgi.py

- Run django server
	- `python manage.py runserver`
- quit witch: 
	- `ctrl + C`
- run init migrations to run the project
	- `python manage.py migrate`
- create superuser
	- `python manage.py createsuperuser `
	- admin:admin
- launch admin panel
	- http://127.0.0.1:8000/admin/
- create django app (module)
	- `django-admin startapp <MODULE_NAME>`
	- exa: `django-admin startapp home, django-admin startapp notes`
NOTES: This will create a folder with the name of your module inside your django project example: `django_test_project/home`, `django_test_project/notes` each module have these files:` __init__.py, admin.py, apps.py, models.py, tests.py, view.py, and migrations folders` 
Each module needs to be add in the `settings.py` of your django project
- module home: 
    - http://127.0.0.1:8000/home/
    - http://127.0.0.1:8000/authorized/

- create migrations based on models
  - `python manage.py makemigrations`
  - run migrations: `python manage.py migrate`