"""
WSGI config for quantum_ai project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.1/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'quantum_ai.settings')

application = get_wsgi_application()
app = application

if os.getenv('VERCEL'):
    try:
        from pathlib import Path
        if not Path('/tmp/db.sqlite3').exists():
            from django.core.management import call_command
            call_command('migrate', interactive=False, verbosity=0)
    except Exception as exc:
        print(f"Vercel cold-start migrate warning: {exc}", flush=True)
