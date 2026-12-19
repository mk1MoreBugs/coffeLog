from django.db import models


class Grinder(models.Model):
    """Кофемолка"""

    class Meta:
        verbose_name = 'Кофемолка'
        verbose_name_plural = 'Кофемолки'
        ordering = ['-date']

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
    date = models.DateField(
        'дата',
        blank=False,
        null=False
    )
    act = models.BooleanField(
        'актуальность (act)',
        default=False,
        blank=False,
        null=False
    )

    def __str__(self):
        return f"{self.name} ({self.date})"
