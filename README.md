# 1. PROJECT STRUCTURE
Final Project Structure
text
construct_manage/
├── construct_manage/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── users/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   ├── decorators.py
│   └── admin.py
├── projects/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── inventory/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── procurement/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── finance/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── reports/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── registration/login.html
│   ├── users/user_list.html
│   ├── users/user_form.html
│   ├── projects/project_list.html
│   ├── projects/project_form.html
│   ├── projects/task_list.html
│   ├── projects/task_form.html
│   ├── inventory/material_list.html
│   ├── inventory/material_form.html
│   ├── inventory/transaction_form.html
│   ├── procurement/po_list.html
│   ├── procurement/po_form.html
│   ├── finance/invoice_list.html
│   ├── finance/invoice_form.html
│   └── reports/inspection_list.html
│   └── reports/inspection_form.html
├── manage.py
└── requirements.txt

# 2. ENVIRONMENT & DATABASE SETUP
1. create virtual environment
2. install dependencies
3. Create the postgresql database
# Run in psql or pgAdmin:
# CREATE DATABASE construction_db;
# CREATE USER con_user WITH PASSWORD 'con_pass';
# GRANT ALL PRIVILEGES ON DATABASE construction_db TO con_user;
4. start projects and app
django-admin startproject construct_manage
cd construct_manage
python manage.py startapp users
python manage.py startapp projects
python manage.py startapp inventory
python manage.py startapp procurement
python manage.py startapp finance
python manage.py startapp reports

5. create templates folders
mkdir -p templates/registration
mkdir -p templates/users
mkdir -p templates/projects
mkdir -p templates/inventory
mkdir -p templates/procurement
mkdir -p templates/finance
mkdir -p templates/reports

6. requirements.txt

# 3. PROJECT CONFIGURATION
construct_manage/settings.py
construct_manage/urls.py

# 4. USER APP
users/models.py
users/decorators.py
users/forms.py
users/views.py
users/urls.py
users/admin.py

# 5. PROJECTS APP
projects/models.py
projects/forms.py
projects/views.py
projects/urls.py
projects/admin.py

# 6. INVENTORY APP (STOREKEEPER)
inventory/models.py
inventory/forms.py
inventory/views.py
inventory/urls.py
inventory/admin.py

# 7. PROCUREMENT APP
procurement/models.py
procurement/forms.py
procurement/views.py
procurement/urls.py
procurement/admin.py

# 8. FINANCE APPS (ACCOUNTANT)
finance/models.py
finance/forms.py
finance/views.py
finance/urls.py
finance/admin.py

# 9. REPORTS APP (CLERKS OF WORKS)
reports/models.py
reports/forms.py
reports/views.py
reports/urls.py
reports/admin.py

# 10. TEMPLATES
templates/base.html
templates/registration/login.html
templates/dashboard.html