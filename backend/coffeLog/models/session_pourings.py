from django.db import models


class SessionPouring(models.Model):
    """Связь сессия-вливание"""

    session = models.ForeignKey(
        Session,
        on_delete=models.CASCADE,
        related_name='pourings'
    )
    pouring = models.ForeignKey(
        Pouring,
        on_delete=models.CASCADE,
        related_name='session_pourings'
    )
    act = models.BooleanField(
        'актуальность (act)',
        default=False,
        blank=True,
        null=False
    )

    class Meta:
        verbose_name = 'Связь сессия-вливание'
        verbose_name_plural = 'Связи сессия-вливание'
        constraints = [
            models.UniqueConstraint(
                fields=['session', 'pouring'],
                name='unique_session_pouring'
            )
        ]

    def __str__(self):
        return f"Session #{self.session.id} - Pouring #{self.pouring.id}"
