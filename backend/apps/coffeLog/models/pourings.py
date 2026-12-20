import uuid

from django.db import models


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
        'BrewLog',
        on_delete=models.PROTECT,
        related_name='pourings',
        verbose_name='заваривание',
        blank=True, null=True
    )
    datetime = models.DateTimeField('datetime')
    pour_weight = models.SmallIntegerField('вес вливания (г)')
    start_time = models.TimeField('время начала')
    end_time = models.TimeField('время окончания', blank=True, null=True)

    def __str__(self):
        return f"Вливание #{self.id} от {self.datetime}"
