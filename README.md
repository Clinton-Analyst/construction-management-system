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
1. Create a virtual environment and install dependencies.
2. For local development, the app uses SQLite by default.
3. To use PostgreSQL locally, set `DATABASE_URL` to your database connection URL.
4. Create the local database tables with `python manage.py migrate`.
5. Start the development server with `python manage.py runserver`.

# 3. VERCEL DEPLOYMENT
Vercel functions cannot connect to a PostgreSQL server running on `localhost`.
Create a managed PostgreSQL database and add these environment variables in the
Vercel project settings for every deployment environment you use:

- `DATABASE_URL`: the managed database's PostgreSQL connection URL. Use the
  provider's pooled URL when available and require SSL.
- `DJANGO_SECRET_KEY`: a newly generated, private Django secret key.
- `DJANGO_ALLOWED_HOSTS`: comma-separated allowed hostnames; `.vercel.app` is
  allowed by default. Include any custom domain here.
- `DJANGO_DEBUG`: set to `False` in production (it defaults to `False` on Vercel).

After setting these variables, redeploy and run `python manage.py migrate`
against the same database before logging in. Never commit or share the database
URL or secret key.

# 4. START PROJECTS AND APP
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

# 5. PROJECT CONFIGURATION
construct_manage/settings.py
construct_manage/urls.py

# 6. USER APP
users/models.py
users/decorators.py
users/forms.py
users/views.py
users/urls.py
users/admin.py

# 7. PROJECTS APP
projects/models.py
projects/forms.py
projects/views.py
projects/urls.py
projects/admin.py

# 8. INVENTORY APP (STOREKEEPER)
inventory/models.py
inventory/forms.py
inventory/views.py
inventory/urls.py
inventory/admin.py

# 9. PROCUREMENT APP
procurement/models.py
procurement/forms.py
procurement/views.py
procurement/urls.py
procurement/admin.py

# 10. FINANCE APPS (ACCOUNTANT)
finance/models.py
finance/forms.py
finance/views.py
finance/urls.py
finance/admin.py

# 11. REPORTS APP (CLERKS OF WORKS)
reports/models.py
reports/forms.py
reports/views.py
reports/urls.py
reports/admin.py

# 12. TEMPLATES
templates/base.html
templates/registration/login.html
templates/dashboard.html

7. Production on Vercel

localhost only exists on your laptop, and Vercel can't reach it. It needs a hosted PostgreSQL database (Neon, Supabase, or Vercel's Postgres integration). Copy that provider's connection string into Vercel under Settings → Environment Variables as DATABASE_URL, alongside DJANGO_SECRET_KEY. Then run migrate once against that database by temporarily putting its URL in your local .env. Your ssl_require=not DEBUG setting already enforces SSL there, which hosted providers require.