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
        'CoffeePack',
        on_delete=models.PROTECT,
        related_name='brew_logs',
        verbose_name='пачка кофе',
    )
    water_source = models.ForeignKey(
        'WaterSource',
        on_delete=models.PROTECT,
        related_name='brew_logs',
        verbose_name='вода',
        db_column='water_batch_id',
    )
    pouring = models.ForeignKey(
        'Pouring',
        on_delete=models.PROTECT,
        related_name='brew_logs',
        verbose_name='вливание',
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
        'Grinder',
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
