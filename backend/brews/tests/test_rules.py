from datetime import time
from decimal import Decimal

import pytest

from brews.domain.rules import validate_brew_log, validate_pouring
from common.errors import InvalidDataError


def validate_valid_brew(coffee_weight: Decimal = Decimal('15.000')) -> None:
    validate_brew_log(
        coffee_weight=coffee_weight,
        water_weight=Decimal('252.700'),
        grind_clicks=21,
        temperature_celsius=96,
        acidity=0,
        sweetness=10,
        bitterness=5,
    )


def test_validate_brew_log_accepts_boundary_values():
    validate_valid_brew()


def test_validate_brew_log_rejects_zero_coffee_weight():
    with pytest.raises(InvalidDataError) as exc_info:
        validate_valid_brew(coffee_weight=Decimal('0'))

    assert 'coffee_weight' in exc_info.value.fields


def test_validate_pouring_rejects_end_before_start():
    with pytest.raises(InvalidDataError) as exc_info:
        validate_pouring(pour_weight=45, start_time=time(0, 1), end_time=time(0, 0))

    assert 'end_time' in exc_info.value.fields
