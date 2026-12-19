from django.db import models


class Pouring(models.Model):
    """Вливания (V60)"""

    class Meta:
        verbose_name = 'Вливание'
        verbose_name_plural = 'Вливания'
        ordering = ['-datetime']

    id = models.UUIDField(
        primary_key=True,
        editable=False,
        unique=True
    )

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
    coffee_weight = models.DecimalField(
        max_digits=10,
        decimal_places=3,
        verbose_name='вес кофе (г)',
        blank=False,
        null=False
    )
    water_weight = models.DecimalField(
        max_digits=10,
        decimal_places=3,
        verbose_name='вес воды (мл)',
        blank=True,
        null=True
    )
    grind_size = models.CharField(
        max_length=50,
        verbose_name='помол',
        blank=True,
        null=True
    )

    def __str__(self):
        return f"Вливание #{self.pour_number} от {self.datetime}"
