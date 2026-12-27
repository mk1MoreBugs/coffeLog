from common.errors import InvalidDataError


def validate_water_source(
    *,
    name: str,
    ppm: int | None,
) -> None:
    fields: dict[str, str] = {}
    if not name.strip():
        fields['name'] = 'Название не может быть пустым'
    if ppm is not None and ppm < 0:
        fields['ppm'] = 'PPM не может быть отрицательным'
    if fields:
        raise InvalidDataError(
            'invalid_water_source',
            'Некорректные данные воды',
            fields=fields,
        )
