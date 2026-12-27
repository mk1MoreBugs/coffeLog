from datetime import datetime, time
from decimal import Decimal
from uuid import UUID

from django.db import transaction

from beans.selectors import get_coffee_pack_or_raise
from brews.domain.rules import validate_brew_log, validate_pouring
from brews.models import BrewLog, Pouring
from brews.selectors import get_brew_log_or_raise
from grinders.selectors import get_grinder_or_raise
from water.selectors import get_water_source_or_raise


@transaction.atomic
def create_brew_log(
    *,
    datetime: datetime,
    coffee_pack_id: UUID,
    water_source_id: UUID,
    coffee_weight: Decimal,
    water_weight: Decimal,
    grind_clicks: int,
    grinder_id: UUID | None = None,
    temperature_celsius: int | None = None,
    total_time_brew: time | None = None,
    acidity: int | None = None,
    sweetness: int | None = None,
    bitterness: int | None = None,
    descriptors: dict | list | str | None = None,
    comment: str | None = None,
) -> BrewLog:
    validate_brew_log(
        coffee_weight=coffee_weight,
        water_weight=water_weight,
        grind_clicks=grind_clicks,
        temperature_celsius=temperature_celsius,
        acidity=acidity,
        sweetness=sweetness,
        bitterness=bitterness,
    )
    coffee_pack = get_coffee_pack_or_raise(pack_id=coffee_pack_id)
    water_source = get_water_source_or_raise(water_id=water_source_id)
    grinder = None if grinder_id is None else get_grinder_or_raise(grinder_id=grinder_id)
    return BrewLog.objects.create(
        datetime=datetime,
        coffee_pack=coffee_pack,
        water_source=water_source,
        coffee_weight=coffee_weight,
        water_weight=water_weight,
        grind_clicks=grind_clicks,
        grinder=grinder,
        temperature_celsius=temperature_celsius,
        total_time_brew=total_time_brew,
        acidity=acidity,
        sweetness=sweetness,
        bitterness=bitterness,
        descriptors=descriptors,
        comment=comment,
    )


@transaction.atomic
def create_pouring(
    *,
    brew_id: UUID,
    datetime: datetime,
    pour_weight: int,
    start_time: time,
    end_time: time | None = None,
) -> Pouring:
    validate_pouring(
        pour_weight=pour_weight,
        start_time=start_time,
        end_time=end_time,
    )
    brew = get_brew_log_or_raise(brew_id=brew_id)
    return Pouring.objects.create(
        brew=brew,
        datetime=datetime,
        pour_weight=pour_weight,
        start_time=start_time,
        end_time=end_time,
    )
