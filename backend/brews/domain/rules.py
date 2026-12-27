from datetime import time
from decimal import Decimal

from common.errors import InvalidDataError

_MAX_TEMPERATURE_C = 100
_MIN_SCORE = 0
_MAX_SCORE = 10


def validate_brew_log(
    *,
    coffee_weight: Decimal,
    water_weight: Decimal,
    grind_clicks: int,
    temperature_celsius: int | None,
    acidity: int | None,
    sweetness: int | None,
    bitterness: int | None,
) -> None:
    fields: dict[str, str] = {}
    if coffee_weight <= 0:
        fields['coffee_weight'] = 'Вес кофе должен быть больше 0'
    if water_weight <= 0:
        fields['water_weight'] = 'Вес воды должен быть больше 0'
    if grind_clicks <= 0:
        fields['grind_clicks'] = 'Помол должен быть больше 0'
    if temperature_celsius is not None and not (0 <= temperature_celsius <= _MAX_TEMPERATURE_C):
        fields['temperature_celsius'] = 'Температура должна быть от 0 до 100 °C'
    for field, score in (
        ('acidity', acidity),
        ('sweetness', sweetness),
        ('bitterness', bitterness),
    ):
        if score is not None and not _MIN_SCORE <= score <= _MAX_SCORE:
            fields[field] = 'Оценка должна быть от 0 до 10'
    if fields:
        raise InvalidDataError(
            'invalid_brew_log',
            'Некорректные данные заваривания',
            fields=fields,
        )


def validate_pouring(
    *,
    pour_weight: int,
    start_time: time,
    end_time: time | None,
) -> None:
    fields: dict[str, str] = {}
    if pour_weight <= 0:
        fields['pour_weight'] = 'Вес вливания должен быть больше 0'
    if end_time is not None and end_time < start_time:
        fields['end_time'] = 'Время окончания не может быть раньше времени начала'
    if fields:
        raise InvalidDataError(
            'invalid_pouring',
            'Некорректные данные вливания',
            fields=fields,
        )
