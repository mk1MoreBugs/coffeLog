"""Доменные ошибки. Чистый Python: без Django, DRF и HTTP."""


class DomainError(Exception):
    """Базовая доменная ошибка: `code` для клиента, `message` для человека."""

    def __init__(
        self,
        code: str,
        message: str,
        *,
        fields: dict[str, str] | None = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.fields = fields or {}


class NotFoundError(DomainError):
    """Запрошенная сущность не найдена."""


class InvalidDataError(DomainError):
    """Входные данные нарушают доменное правило."""
