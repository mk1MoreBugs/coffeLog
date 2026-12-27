import uuid

from django.db import models


class WaterSource(models.Model):
    """Вода"""

    class Meta:
        db_table = 'WaterSource'
        verbose_name = 'Вода'
        verbose_name_plural = 'Вода'
        ordering = ['-date']

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )
    name = models.CharField('название', max_length=100)
    date = models.DateField('дата')
    ppm = models.SmallIntegerField('ppm', blank=True, null=True)
    act = models.BooleanField('актуальность (act)', default=True, db_default=True)

    def __str__(self):
        return f'{self.name} ({self.date})'
