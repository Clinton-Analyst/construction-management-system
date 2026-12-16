#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
from pathlib import Path
import subprocess
import sys


def main():
    """Run administrative tasks."""
    project_dir = Path(__file__).resolve().parent
    venv_python = project_dir / '.venv' / ('Scripts/python.exe' if os.name == 'nt' else 'bin/python')
    if venv_python.is_file() and Path(sys.prefix).resolve() != (project_dir / '.venv').resolve():
        # Keep `python manage.py ...` on the project's installed dependencies.
        try:
            raise SystemExit(subprocess.call([str(venv_python), *sys.argv]))
        except KeyboardInterrupt:
            raise SystemExit(130)
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'construct_manage.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
