# Django starter

A [Django](https://www.djangoproject.com/) app with a PostgreSQL database, Gunicorn and
WhiteNoise, ready to deploy on [StackBlaze](https://www.stackblaze.com).

```
config/          settings, URLs, WSGI
notes/           an example app: a Note model, its admin, the home page view and template
static/          your CSS and images, served by WhiteNoise
start.sh         container start: wait for the database, migrate, create the admin, run Gunicorn
Dockerfile       python:3.15 image, runs as a non-root user
```

On start, migrations run and an admin user is created from `DJANGO_SUPERUSER_USERNAME` and
`DJANGO_SUPERUSER_PASSWORD` (once; an existing user is left alone). Sign in at `/admin/`.

## Run it locally

Without `PGHOST` the app uses a local SQLite file, so no database setup is needed:

```sh
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
export DJANGO_DEBUG=1
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver      # http://localhost:8000
```

## Make it yours

1. Click **Use this template** on GitHub to get your own copy of this repo.
2. Add your apps and models, then run `python manage.py makemigrations` and commit the
   migration files.
3. Push. The **Build image** workflow publishes your image to
   `ghcr.io/<your-account>/<your-repo>` (`<VERSION>` from the `VERSION` file, plus
   `<VERSION>-<commit>`).
4. On GitHub, open the package's settings and make it public (or keep it private and give
   StackBlaze credentials for it).
5. In StackBlaze, add a service from that Docker image with a PostgreSQL database, and set the
   variables below. Migrations run on every start.

## Configuration

| Variable | Meaning |
|---|---|
| `DJANGO_SECRET_KEY` | required in production: a long random value |
| `APP_URL` | public URL, e.g. `https://myapp.example.com` (allowed host and CSRF origin) |
| `DJANGO_ALLOWED_HOSTS` | extra host names, comma-separated |
| `PGHOST` `PGPORT` `PGDATABASE` `PGUSER` `PGPASSWORD` | PostgreSQL; without `PGHOST`, SQLite |
| `DJANGO_SUPERUSER_USERNAME` `DJANGO_SUPERUSER_PASSWORD` `DJANGO_SUPERUSER_EMAIL` | admin user created on first start |
| `DJANGO_DEBUG` | `1` for local development only |
| `PORT` | port Gunicorn listens on (default `8000`) |
| `WEB_CONCURRENCY` | Gunicorn worker processes (default `2`) |

`/health` answers `{"status": "ok"}` for health checks.

## License

MIT
