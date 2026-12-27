from datetime import date

from django.db import transaction

from beans.domain.rules import validate_coffee_pack
from beans.models import CoffeePack


@transaction.atomic
def create_coffee_pack(
    *,
    name: str,
    roast_date: date,
    opening_date: date,
    descriptors: dict | list | str | None = None,
    vendor: str | None = None,
    processing_method: str | None = None,
    act: bool = True,
) -> CoffeePack:
    validate_coffee_pack(name=name, roast_date=roast_date, opening_date=opening_date)
    return CoffeePack.objects.create(
        name=name,
        roast_date=roast_date,
        opening_date=opening_date,
        descriptors=descriptors,
        vendor=vendor,
        processing_method=processing_method,
        act=act,
    )
