from django.db import models


class Pouring(models.Model):
    """Вливания (V60)"""

    datetime = models.DateTimeField(
        'datetime',
        blank=False,
        null=False
    )
    pour_number = models.IntegerField(
        'номер вливания',
        unique=True,
        blank=False,
        null=False
    )
    is_bloom = models.BooleanField(
        'is_bloom',
        default=False,
        blank=True,
        null=False
    )
    pour_weight = models.DecimalField(
        max_digits=10,
        decimal_places=3,
        verbose_name='вес вливания (г)',
        blank=False,
        null=False
    )
    start_time = models.TimeField(
        'время начала',
        db_column='start_time',
        blank=False,
        null=False
    )
    end_time = models.TimeField(
        'время окончания',
        db_column='end_time',
        blank=True,
        null=True
    )

    class Meta:
        verbose_name = 'Вливание'
        verbose_name_plural = 'Вливания'
        ordering = ['datetime']

    def __str__(self):
        return f"Pouring #{self.id} - {self.pour_number}g at {self.datetime}"
