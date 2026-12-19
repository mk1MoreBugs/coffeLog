from django.db import models


class SessionPouring(models.Model):
    """Связь сессия-вливание"""

    class Meta:
        verbose_name = 'Связь сессия-вливание'
        verbose_name_plural = 'Связи сессия-вливание'
        ordering = ['session', 'pouring']

    id = models.UUIDField(
        primary_key=True,
        editable=False,
        unique=True
    )

    session = models.ForeignKey(
        'Session',
        on_delete=models.CASCADE,
        related_name='session_pourings'
    )
    pouring = models.ForeignKey(
        Pouring,
        on_delete=models.CASCADE,
        related_name='session_pourings_map'
    )
    act = models.BooleanField(
        'актуальность (act)',
        default=False,
        blank=True,
        null=True
    )

    def __str__(self):
        return f"Session {self.session.id} - Pouring {self.pouring.id}"
