"""
WSGI config for construct_manage project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os

from django.conf import settings
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'construct_manage.settings')

django_application = get_wsgi_application()


def deployment_setup_page(environ, start_response):
    """Confirm a new Vercel deployment while its Neon database is being set up."""
    body = (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<title>Construction Manager setup</title>'
        '<main style="font: 1rem system-ui; max-width: 40rem; '
        'margin: 4rem auto; padding: 0 1rem">'
        '<h1>Construction Manager is deployed</h1>'
        '<p>The database is not connected yet. Add your Neon connection '
        'string as <code>DATABASE_URL</code> in your Vercel project environment '
        'variables, then redeploy.</p></main></html>'
    ).encode('utf-8')
    start_response('200 OK', [
        ('Content-Type', 'text/html; charset=utf-8'),
        ('Content-Length', str(len(body))),
    ])
    return [body]


application = deployment_setup_page if settings.DEPLOYMENT_SETUP_PENDING else django_application
