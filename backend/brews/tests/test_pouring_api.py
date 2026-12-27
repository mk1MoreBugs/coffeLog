import uuid
from datetime import date
from decimal import Decimal

import pytest
from django.urls import reverse

from beans.models import CoffeePack
from brews.models import BrewLog, Pouring
from water.models import WaterSource


@pytest.fixture
def brew_log(db) -> BrewLog:
    pack = CoffeePack.objects.create(
        name='Бочка радуга кофе 23.12.25',
        roast_date=date(2025, 12, 23),
        opening_date=date(2025, 12, 31),
    )
    water = WaterSource.objects.create(name='Магнит Ручеёк', date=date(2025, 12, 1), ppm=50)
    return BrewLog.objects.create(
        datetime='2026-01-12T10:00:00+03:00',
        coffee_pack=pack,
        water_source=water,
        coffee_weight=Decimal('15.000'),
        water_weight=Decimal('252.700'),
        grind_clicks=21,
    )


def pouring_payload(brew_log):
    return {
        'brew_id': str(brew_log.id),
        'datetime': '2026-01-12T10:00:00+03:00',
        'pour_weight': 45,
        'start_time': '00:00:00',
        'end_time': '00:00:15',
    }


@pytest.mark.django_db
def test_create_pouring_saves_pouring(api_client, brew_log):
    response = api_client.post(
        reverse('brews:pouring-list'), pouring_payload(brew_log), format='json'
    )

    assert response.status_code == 201
    assert response.json()['brew'] == str(brew_log.id)
    assert response.json()['pour_weight'] == 45
    pouring = Pouring.objects.get(pk=response.json()['id'])
    assert pouring.brew_id == brew_log.id


@pytest.mark.django_db
def test_create_pouring_rejects_end_before_start(api_client, brew_log):
    payload = {**pouring_payload(brew_log), 'start_time': '00:01:00', 'end_time': '00:00:15'}

    response = api_client.post(reverse('brews:pouring-list'), payload, format='json')

    assert response.status_code == 400
    assert response.json()['code'] == 'invalid_pouring'
    assert 'end_time' in response.json()['fields']
    assert Pouring.objects.count() == 0


@pytest.mark.django_db
def test_create_pouring_rejects_non_positive_weight(api_client, brew_log):
    payload = {**pouring_payload(brew_log), 'pour_weight': 0}

    response = api_client.post(reverse('brews:pouring-list'), payload, format='json')

    assert response.status_code == 400
    assert response.json()['code'] == 'invalid_pouring'
    assert 'pour_weight' in response.json()['fields']
    assert Pouring.objects.count() == 0


@pytest.mark.django_db
def test_create_pouring_returns_404_when_brew_missing(api_client):
    payload = {
        **pouring_payload_split(),
        'brew_id': str(uuid.uuid4()),
    }

    response = api_client.post(reverse('brews:pouring-list'), payload, format='json')

    assert response.status_code == 404
    assert response.json()['code'] == 'brew_log_not_found'
    assert Pouring.objects.count() == 0


def pouring_payload_split():
    return {
        'datetime': '2026-01-12T10:00:00+03:00',
        'pour_weight': 45,
        'start_time': '00:00:00',
        'end_time': '00:00:15',
    }


@pytest.mark.django_db
def test_list_pourings_returns_paginated_pourings(api_client, brew_log):
    pouring = Pouring.objects.create(
        brew=brew_log,
        datetime='2026-01-12T10:00:00+03:00',
        pour_weight=45,
        start_time='00:00:00',
        end_time='00:00:15',
    )

    response = api_client.get(reverse('brews:pouring-list'))

    assert response.status_code == 200
    assert response.json()['count'] == 1
    assert response.json()['results'][0]['id'] == str(pouring.id)


@pytest.mark.django_db
def test_get_pouring_returns_404_when_missing(api_client):
    response = api_client.get(reverse('brews:pouring-detail', kwargs={'pk': uuid.uuid4()}))

    assert response.status_code == 404
    assert response.json()['code'] == 'pouring_not_found'
