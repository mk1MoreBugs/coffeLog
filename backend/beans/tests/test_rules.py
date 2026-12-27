from datetime import date

import pytest

from beans.domain.rules import validate_coffee_pack
from common.errors import InvalidDataError


def test_validate_coffee_pack_accepts_same_roast_and_opening_date():
    validate_coffee_pack(
        name='Бразилия', roast_date=date(2026, 1, 19), opening_date=date(2026, 1, 19)
    )


def test_validate_coffee_pack_rejects_opening_before_roast():
    with pytest.raises(InvalidDataError) as exc_info:
        validate_coffee_pack(
            name='Бразилия',
            roast_date=date(2026, 1, 19),
            opening_date=date(2026, 1, 18),
        )

    assert 'opening_date' in exc_info.value.fields
