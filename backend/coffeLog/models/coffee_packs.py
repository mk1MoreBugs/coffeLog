from django.db import models


class CoffeePack(models.Model):
    """Пачка кофе"""

    class Meta:
        verbose_name = 'Пачка кофе'
        verbose_name_plural = 'Пачки кофе'
        ordering = ['-roast_date']

    id = models.UUIDField(
        primary_key=True,
        editable=False,
        unique=True
    )

    name = models.CharField(
        max_length=100,
        verbose_name='название',
        blank=False,
        null=False
    )
    roast_date = models.DateField(
        'дата обжарки',
        blank=False,
        null=False
    )
    opening_date = models.DateField(
        'дата вскрытия',
        blank=False,
        null=False
    )
    descriptors = models.TextField(
        'дескрипторы',
        blank=True,
        null=True
    )
    vendor = models.CharField(
        max_length=100,
        verbose_name='вендор',
        blank=True,
        null=True
    )
    processing_method = models.CharField(
        max_length=100,
        verbose_name='обработка',
        blank=True,
        null=True
    )
    act = models.BooleanField(
        'актуальность (act)',
        default=False,
        blank=False,
        null=False
    )
    comment = models.TextField(
        'комментарий',
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.name} (обжарено {self.roast_date})"
