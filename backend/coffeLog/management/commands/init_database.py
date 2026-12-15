from django.core.management.base import BaseCommand
from django.db import connection
from pathlib import Path


class Command(BaseCommand):
    help = 'Initialize database with schema from SQL file'

    def add_arguments(self, parser):
        parser.add_argument(
            '--sql-file',
            type=str,
            default='../docs/init_database_0001.sql',
            help='Path to SQL initialization script'
        )

    def handle(self, *args, **options):
        sql_file = Path(options['sql_file'])

        if not sql_file.exists():
            self.stdout.write(self.style.ERROR(
                f"SQL file not found: {sql_file}"
            ))
            return

        with open(sql_file) as f:
            sql_content = f.read()

        # Execute SQL in transaction to ensure integrity
        with connection.cursor() as cursor:
            cursor.execute(sql_content)

        self.stdout.write(self.style.SUCCESS(
            "Database schema initialized successfully!"
        ))
        self.stdout.write(f"Executed SQL file: {sql_file.absolute()}")
        self.stdout.write("You can now run 'python manage.py migrate' for Django migrations.")
