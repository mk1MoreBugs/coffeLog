from django.apps import AppConfig


class CoffeLogConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    # TODO: переименовать пакет coffeLog в coffeelog при рефакторинге.
    name = 'coffeLog'
    verbose_name = 'CoffeLog'
