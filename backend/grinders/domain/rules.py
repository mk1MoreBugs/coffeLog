from common.errors import InvalidDataError


def validate_grinder(*, name: str) -> None:
    if not name.strip():
        raise InvalidDataError(
            'invalid_grinder',
            'Некорректные данные кофемолки',
            fields={'name': 'Название не может быть пустым'},
        )
