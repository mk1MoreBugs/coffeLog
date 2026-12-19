from django.db import models


class WaterBatch(models.Model):
    """Вода"""

    class Meta:
        verbose_name = 'Вода'
        verbose_name_plural = 'Воды'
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
    ppm = models.DecimalField(
        max_digits=10,
        decimal_places=3,
        verbose_name='ppm',
        blank=True,
        null=True
    )
    act = models.BooleanField(
        'актуальность (act)',
        default=False,
        blank=False,
        null=False
    )

    class Meta:
        verbose_name = 'Вода'
        verbose_name_plural = 'Вода'
        ordering = ['-date']

    def __str__(self):
        return f"{self.name} ({self.date}) - PPM: {self.ppm if self.ppm else 'N/A'}"
