from django.db import migrations

SAMPLE_NOTES = [
    (
        "Welcome to your Django app",
        "These notes live in the database. Edit or delete them in the admin.",
    ),
    (
        "Where things are",
        "Models are in notes/models.py, the page is notes/templates/notes/home.html, "
        "and settings read everything environment-specific from environment variables.",
    ),
    (
        "Next step: your own model",
        "Add a model, run makemigrations, and push. Migrations run on every start.",
    ),
]


def add_samples(apps, schema_editor):
    Note = apps.get_model("notes", "Note")
    for title, body in reversed(SAMPLE_NOTES):
        Note.objects.create(title=title, body=body)


def remove_samples(apps, schema_editor):
    Note = apps.get_model("notes", "Note")
    Note.objects.filter(title__in=[title for title, _ in SAMPLE_NOTES]).delete()


class Migration(migrations.Migration):
    dependencies = [("notes", "0001_initial")]
    operations = [migrations.RunPython(add_samples, remove_samples)]
