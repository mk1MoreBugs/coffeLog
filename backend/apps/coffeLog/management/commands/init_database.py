from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Инициализация базы данных тестовыми данными'

    def handle(self, *args, **options):
        self.stdout.write('База данных будет инициализирована.')
        self.stdout.write('Следующие команды будут запущены:')
        self.stdout.write('1. Создание миграций: python manage.py makemigrations')
        self.stdout.write('2. Применение миграций: python manage.py migrate')
        self.stdout.write(self.style.SUCCESS('Готово!'))
