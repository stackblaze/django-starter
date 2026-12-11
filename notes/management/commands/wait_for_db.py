import time

from django.core.management.base import BaseCommand, CommandError
from django.db import connection
from django.db.utils import OperationalError


class Command(BaseCommand):
    help = "Wait until the database accepts a login (it can start after the app)."

    def add_arguments(self, parser):
        parser.add_argument("--timeout", type=int, default=300)

    def handle(self, *args, timeout, **options):
        deadline = time.monotonic() + timeout
        while True:
            try:
                connection.ensure_connection()
                self.stdout.write("Database is ready.")
                return
            except OperationalError as error:
                if time.monotonic() > deadline:
                    raise CommandError(f"Database not ready after {timeout} s: {error}")
                self.stdout.write("Waiting for the database...")
                connection.close()
                time.sleep(3)
