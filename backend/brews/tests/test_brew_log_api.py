import uuid
from datetime import date
from decimal import Decimal

import pytest
from django.urls import reverse

from beans.models import CoffeePack
from brews.models import BrewLog
from grinders.models import Grinder
from water.models import WaterSource


@pytest.fixture
def coffee_pack(db) -> CoffeePack:
    return CoffeePack.objects.create(
        name='Бочка радуга кофе 23.12.25',
        roast_date=date(2025, 12, 23),
        opening_date=date(2025, 12, 31),
    )


@pytest.fixture
def water_source(db) -> WaterSource:
    return WaterSource.objects.create(name='Магнит Ручеёк', date=date(2025, 12, 1), ppm=50)


@pytest.fixture
def grinder(db) -> Grinder:
    return Grinder.objects.create(name='timemore C2', date=date(2025, 12, 1))


def brew_log_payload(coffee_pack, water_source, grinder=None):
    payload = {
        'datetime': '2026-01-12T10:00:00+03:00',
        'coffee_pack_id': str(coffee_pack.id),
        'water_source_id': str(water_source.id),
        'coffee_weight': '15.000',
        'water_weight': '252.700',
        'grind_clicks': 21,
        'temperature_celsius': 96,
        'total_time_brew': '00:03:07',
        'acidity': 3,
        'sweetness': 6,
        'bitterness': 4,
        'descriptors': 'горький шоколад, сухофрукты, нектарин',
        'comment': '',
    }
    if grinder is not None:
        payload['grinder_id'] = str(grinder.id)
    return payload


@pytest.mark.django_db
def test_create_brew_log_saves_log(api_client, coffee_pack, water_source, grinder):
    payload = brew_log_payload(coffee_pack, water_source, grinder)

    response = api_client.post(reverse('brews:brew-log-list'), payload, format='json')

    assert response.status_code == 201
    assert response.json()['coffee_pack'] == str(coffee_pack.id)
    assert response.json()['temperature_celsius'] == 96
    brew_log = BrewLog.objects.get(pk=response.json()['id'])
    assert brew_log.coffee_weight == Decimal('15.000')
    assert brew_log.water_source_id == water_source.id
    assert brew_log.grinder_id == grinder.id


@pytest.mark.django_db
def test_create_brew_log_rejects_non_positive_weight(api_client, coffee_pack, water_source):
    payload = brew_log_payload(coffee_pack, water_source, None)
    payload['coffee_weight'] = '0'

    response = api_client.post(reverse('brews:brew-log-list'), payload, format='json')

    assert response.status_code == 400
    assert response.json()['code'] == 'invalid_brew_log'
    assert 'coffee_weight' in response.json()['fields']
    assert BrewLog.objects.count() == 0


@pytest.mark.django_db
def test_create_brew_log_returns_404_when_coffee_pack_missing(
    api_client, coffee_pack, water_source
):
    payload = brew_log_payload(coffee_pack, water_source, None)
    payload['coffee_pack_id'] = str(uuid.uuid4())

    response = api_client.post(reverse('brews:brew-log-list'), payload, format='json')

    assert response.status_code == 404
    assert response.json()['code'] == 'coffee_pack_not_found'
    assert BrewLog.objects.count() == 0


@pytest.mark.django_db
def test_list_brew_logs_returns_paginated_logs_newest_first(api_client, coffee_pack, water_source):
    older = BrewLog.objects.create(
        datetime='2026-01-12T10:00:00+03:00',
        coffee_pack=coffee_pack,
        water_source=water_source,
        coffee_weight=Decimal('12.000'),
        water_weight=Decimal('203.000'),
        grind_clicks=19,
    )
    newer = BrewLog.objects.create(
        datetime='2026-01-13T10:00:00+03:00',
        coffee_pack=coffee_pack,
        water_source=water_source,
        coffee_weight=Decimal('12.000'),
        water_weight=Decimal('203.000'),
        grind_clicks=19,
    )

    response = api_client.get(reverse('brews:brew-log-list'))

    assert response.status_code == 200
    assert response.json()['count'] == 2
    assert [item['id'] for item in response.json()['results']] == [
        str(newer.id),
        str(older.id),
    ]


@pytest.mark.django_db
def test_get_brew_log_returns_404_when_missing(api_client):
    response = api_client.get(reverse('brews:brew-log-detail', kwargs={'pk': uuid.uuid4()}))

    assert response.status_code == 404
    assert response.json()['code'] == 'brew_log_not_found'
