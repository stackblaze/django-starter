#!/bin/sh
# Container start: wait for the database, apply migrations, create the admin user once,
# then serve with Gunicorn.
set -e
python manage.py wait_for_db
python manage.py migrate --noinput
python manage.py ensure_admin
exec gunicorn config.wsgi --bind "0.0.0.0:${PORT}" --workers "${WEB_CONCURRENCY:-2}" --access-logfile -
