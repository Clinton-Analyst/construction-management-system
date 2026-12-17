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
From the directory containing `manage.py`, run these commands in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/ after the server starts. When `.venv` is present,
`manage.py` also selects it automatically if you run `python manage.py ...` from
a system Python. This prevents errors such as
`ModuleNotFoundError: No module named 'crispy_forms'`.

Local development uses SQLite by default. To use PostgreSQL locally, set
`DATABASE_URL` to your database connection URL before running migrations.

# 3. VERCEL DEPLOYMENT
The current Vercel project is connected to
`JAPHES/construction-management-system`. The shared development repository is
`Clinton-Analyst/construction-management-system`. Their `main` branches were
synchronized when this guidance was written. A push to the shared repository
alone does not update the Vercel-connected repository. The project owner must
keep both branches synchronized until Vercel is connected to one shared source
repository.

For team-wide automatic deployments from a private repository, use a Vercel Pro
team with each commit author connected to GitHub and added to the Vercel team.
The current Hobby project can block deployments authored by other contributors.
The Vercel project must be connected to the repository receiving the team's
commits, with Production tracking `main`. Because the shared repository belongs
to a personal GitHub account, its owner must connect it to Vercel; a GitHub
collaborator cannot create that connection.

This repository has no Vercel account or project ID. Its old `vercel.json`
route was removed. Vercel detects Django from `manage.py`, collects static
files, and serves them from its CDN. `.python-version` selects Python 3.14.

1. Push the current source changes to a GitHub repository you can access from
   your own Vercel account. If this is someone else's repository, ask for a
   branch to be merged or fork it into your GitHub account. Commit the source,
   templates, dependency and deployment files, including deletion of
   `vercel.json`. Do not commit `.env`, `.venv`, SQLite data, or `__pycache__`.
2. Sign in at [Vercel](https://vercel.com/) with your own account. On the
   dashboard choose **Add New > Project** (or **New Project**), connect GitHub
   if asked, and **Import** that repository. Set the **Root Directory** to the
   folder containing `manage.py` (the repository root in this project). Keep
   the automatically detected framework and build/output settings; do not add
   a build command or an old `vercel.json` route. Keep Vercel's **Automatically
   expose System Environment Variables** setting enabled so `VERCEL=1` is
   available to Django.
3. Before pressing **Deploy**, open **Environment Variables** on the import
   screen. Add `DJANGO_SECRET_KEY` for Production. Generate its value locally
   in PowerShell and paste the output privately into Vercel:

   ```powershell
   .\.venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

   `DJANGO_DEBUG=False` is optional on Vercel; the app forces debug off there.
   Leave `DATABASE_URL` unset for this first deployment. Select **Deploy**.
   Opening the deployment URL should show **Construction Manager is deployed**
   with a message that its database is still pending. The app itself becomes
   available after the remaining steps.
4. If Neon says **"To create a new project, use the Neon Postgres integration
   in Vercel"**, open the [Neon integration in the Vercel Marketplace](https://vercel.com/marketplace/neon)
   while signed in to your own Vercel account. Click **Install**, choose
   **Create New Neon Account**, choose your Vercel team, region and plan, then
   create the database. This project uses Django's own authentication, so you
   can turn off Neon's optional Auth service. Connect the new database to this
   Vercel project for **Production**. Leave **Custom Prefix** blank so the
   integration can add `DATABASE_URL` and `DATABASE_URL_UNPOOLED`. See the
   [Neon Vercel-managed integration guide](https://neon.com/docs/guides/vercel-managed-integration).
   If you already have a separate Neon-managed organization, you can instead
   create the project there and add its connection URL to Vercel manually.
5. In **Vercel > Storage > your Neon database**, click **Open in Neon**. In
   Neon's **Connect** dialog, select the production branch and copy its
   password-based **direct** PostgreSQL URL with Connection pooling off.
   Turn pooling on and copy the **pooled** URL (hostname contains `-pooler`)
   for the running app. Both URLs should include `sslmode=require`. Keep them
   private; do not paste them into a chat or commit them.
6. Create the schema and your administrator account in Neon. In PowerShell,
   from this folder, use the **direct** URL for these commands:

   ```powershell
   $env:DATABASE_URL = Read-Host 'Paste the DIRECT Neon URL'
   python manage.py migrate
   python manage.py createsuperuser
   Remove-Item Env:DATABASE_URL
   ```

   `manage.py` selects the local `.venv` automatically when present. If your
   `.env` contains `DATABASE_URL`, remove it too before returning to SQLite.
7. In **Vercel project > Settings > Environment Variables**, add the
   password-based pooled URL as `DJANGO_DATABASE_URL` for Production. This
   takes priority over the integration's `DATABASE_URL`, including if that
   URL is passwordless and intended for token-aware clients. Then create a
   deployment from the latest `main` branch under **Deployments > Create
   Deployment**. Redeploying an old deployment rebuilds its old commit. The
   setup page will then be replaced by Django. If you used a separate
   Neon-managed project without the Vercel integration, you can set
   `DATABASE_URL` directly instead.
8. Open your Vercel URL at `/accounts/login/`, sign in with the Neon superuser,
   and confirm `/admin/` has its styles. If you use a custom domain, set
   `DJANGO_ALLOWED_HOSTS=.vercel.app,your-domain.example` in Vercel and
   redeploy. For schema changes later, run migrations with the direct Neon URL
   before redeploying the changed app. Use a separate Neon branch for Preview
   deployments if you enable them.

The application uses PostgreSQL when `DJANGO_DATABASE_URL` or `DATABASE_URL`
is set; local development otherwise uses SQLite. A fresh Neon database has no
local SQLite accounts or records. Vercel static output is not persistent user
file storage.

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
