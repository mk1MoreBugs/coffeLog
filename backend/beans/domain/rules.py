from datetime import date

from common.errors import InvalidDataError


def validate_coffee_pack(
    *,
    name: str,
    roast_date: date,
    opening_date: date,
) -> None:
    fields: dict[str, str] = {}
    if not name.strip():
        fields['name'] = 'Название не может быть пустым'
    if opening_date < roast_date:
        fields['opening_date'] = 'Дата вскрытия не может быть раньше даты обжарки'
    if fields:
        raise InvalidDataError(
            'invalid_coffee_pack',
            'Некорректные данные пачки кофе',
            fields=fields,
        )
