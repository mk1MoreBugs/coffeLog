from django.db import models


class Session(models.Model):
    """Сессия приготовления кофе"""

    class Meta:
        verbose_name = 'Сессия'
        verbose_name_plural = 'Сессии'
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
    coffee_pack = models.ForeignKey(
        CoffeePack,
        on_delete=models.PROTECT,
        related_name='sessions'
    )
    water_batch = models.ForeignKey(
        WaterBatch,
        on_delete=models.PROTECT,
        related_name='sessions'
    )
    pour_number = models.IntegerField(
        'номер вливания',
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
        blank=False,
        null=False
    )
    grind_size = models.CharField(
        max_length=50,
        verbose_name='помол',
        blank=True,
        null=True
    )
    grinder = models.ForeignKey(
        Grinder,
        on_delete=models.PROTECT,
        related_name='sessions'
    )
    temperature_celsius = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        verbose_name='температура воды (°C)',
        blank=True,
        null=True
    )
    total_time_minutes = models.IntegerField(
        'общее время пролива (мин)',
        blank=True,
        null=True
    )
    acidity = models.CharField(
        max_length=50,
        verbose_name='кислотность',
        blank=True,
        null=True
    )
    sweetness = models.CharField(
        max_length=50,
        verbose_name='сладость',
        blank=True,
        null=True
    )
    bitterness = models.CharField(
        max_length=50,
        verbose_name='горечь',
        blank=True,
        null=True
    )
    descriptors = models.TextField(
        'дескрипторы вкуса',
        blank=True,
        null=True
    )
    comment = models.TextField(
        'комментарий',
        blank=True,
        null=True
    )
