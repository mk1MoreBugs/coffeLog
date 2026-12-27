from datetime import date

from django.db import transaction

from water.domain.rules import validate_water_source
from water.models import WaterSource


@transaction.atomic
def create_water_source(
    *,
    name: str,
    date: date,
    ppm: int | None = None,
    act: bool = True,
) -> WaterSource:
    validate_water_source(name=name, ppm=ppm)
    return WaterSource.objects.create(name=name, date=date, ppm=ppm, act=act)
