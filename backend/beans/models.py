import uuid

from django.db import models


class CoffeePack(models.Model):
    """Пачка кофе"""

    class Meta:
        db_table = 'CoffeePacks'
        verbose_name = 'Пачка кофе'
        verbose_name_plural = 'Пачки кофе'
        ordering = ['-roast_date']

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )
    name = models.CharField('название', max_length=100)
    roast_date = models.DateField('дата обжарки')
    opening_date = models.DateField('дата вскрытия')
    descriptors = models.JSONField('дескрипторы', blank=True, null=True)
    vendor = models.CharField('вендор', max_length=100, blank=True, null=True)
    processing_method = models.CharField(
        'обработка',
        max_length=100,
        blank=True,
        null=True,
    )
    act = models.BooleanField('актуальность (act)', default=True, db_default=True)

    def __str__(self):
        return f"{self.name} (обжарено {self.roast_date})"
