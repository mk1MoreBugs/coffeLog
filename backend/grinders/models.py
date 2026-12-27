import uuid

from django.db import models


class Grinder(models.Model):
    """Кофемолка"""

    class Meta:
        db_table = 'Grinders'
        verbose_name = 'Кофемолка'
        verbose_name_plural = 'Кофемолки'
        ordering = ['-date']

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )
    name = models.CharField('название', max_length=100)
    date = models.DateField('дата')
    act = models.BooleanField('актуальность (act)', default=True, db_default=True)

    def __str__(self):
        return f'{self.name} ({self.date})'
