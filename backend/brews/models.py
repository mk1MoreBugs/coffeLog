import uuid

from django.db import models


class BrewLog(models.Model):
    """Журнал завариваний"""

    class Meta:
        db_table = 'BrewLogs'
        verbose_name = 'Заваривание'
        verbose_name_plural = 'Журнал завариваний'
        ordering = ['-datetime']

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )
    datetime = models.DateTimeField('время начала сессии')
    coffee_pack = models.ForeignKey(
        'beans.CoffeePack',
        on_delete=models.PROTECT,
        related_name='brew_logs',
        verbose_name='пачка кофе',
    )
    water_source = models.ForeignKey(
        'water.WaterSource',
        on_delete=models.PROTECT,
        related_name='brew_logs',
        verbose_name='вода',
        db_column='water_batch_id',
    )
    coffee_weight = models.DecimalField(
        'вес кофе (г)',
        max_digits=10,
        decimal_places=3,
    )
    water_weight = models.DecimalField(
        'вес воды (мл)',
        max_digits=10,
        decimal_places=3,
    )
    grind_clicks = models.SmallIntegerField('помол (клики)')
    grinder = models.ForeignKey(
        'grinders.Grinder',
        on_delete=models.PROTECT,
        related_name='brew_logs',
        verbose_name='кофемолка',
        blank=True,
        null=True,
    )
    temperature_celsius = models.SmallIntegerField(
        'температура воды (°C)',
        blank=True,
        null=True,
    )
    total_time_brew = models.TimeField(
        'общее время пролива',
        blank=True,
        null=True,
    )
    acidity = models.SmallIntegerField('кислотность', blank=True, null=True)
    sweetness = models.SmallIntegerField('сладость', blank=True, null=True)
    bitterness = models.SmallIntegerField('горечь', blank=True, null=True)
    descriptors = models.JSONField('дескрипторы', blank=True, null=True)
    comment = models.TextField('комментарий', blank=True, null=True)

    def __str__(self):
        return f"Заваривание {self.id} от {self.datetime}"


class Pouring(models.Model):
    """Вливание"""

    class Meta:
        db_table = 'Pourings'
        verbose_name = 'Вливание'
        verbose_name_plural = 'Вливания'
        ordering = ['-datetime']

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )
    brew_id = models.ForeignKey(
        'brews.BrewLog',
        on_delete=models.PROTECT,
        related_name='pourings',
        verbose_name='заваривание',
        blank=True,
        null=True,
    )
    datetime = models.DateTimeField('datetime')
    pour_weight = models.SmallIntegerField('вес вливания (г)')
    start_time = models.TimeField('время начала')
    end_time = models.TimeField('время окончания', blank=True, null=True)

    def __str__(self):
        return f"Вливание #{self.id} от {self.datetime}"
