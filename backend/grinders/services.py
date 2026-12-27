from datetime import date

from django.db import transaction

from grinders.domain.rules import validate_grinder
from grinders.models import Grinder


@transaction.atomic
def create_grinder(
    *,
    name: str,
    date: date,
    act: bool = True,
) -> Grinder:
    validate_grinder(name=name)
    return Grinder.objects.create(name=name, date=date, act=act)
