import uuid
from datetime import date

import pytest
from django.urls import reverse

from beans.models import CoffeePack

PACK_PAYLOAD = {
    'name': 'Бочка радуга кофе 23.12.25',
    'roast_date': '2025-12-23',
    'opening_date': '2025-12-31',
    'descriptors': 'Бурбон, вишня, шоколадный ликёр',
    'vendor': 'Радуга кофе',
    'processing_method': 'Натуральная',
}


@pytest.mark.django_db
def test_create_coffee_pack_saves_pack(api_client):
    response = api_client.post(reverse('beans:coffee-pack-list'), PACK_PAYLOAD, format='json')

    assert response.status_code == 201
    assert response.json()['name'] == PACK_PAYLOAD['name']
    assert response.json()['act'] is True
    pack = CoffeePack.objects.get(pk=response.json()['id'])
    assert pack.roast_date == date(2025, 12, 23)
    assert pack.opening_date == date(2025, 12, 31)


@pytest.mark.django_db
def test_create_coffee_pack_rejects_opening_before_roast(api_client):
    payload = {**PACK_PAYLOAD, 'opening_date': '2025-12-01'}

    response = api_client.post(reverse('beans:coffee-pack-list'), payload, format='json')

    assert response.status_code == 400
    assert response.json()['code'] == 'invalid_coffee_pack'
    assert 'opening_date' in response.json()['fields']
    assert CoffeePack.objects.count() == 0


@pytest.mark.django_db
def test_list_coffee_packs_returns_paginated_packs_newest_roast_first(api_client):
    older = CoffeePack.objects.create(
        name='Колумбия', roast_date=date(2025, 12, 7), opening_date=date(2025, 12, 10)
    )
    newer = CoffeePack.objects.create(
        name='Бразилия', roast_date=date(2026, 1, 19), opening_date=date(2026, 1, 20)
    )

    response = api_client.get(reverse('beans:coffee-pack-list'))

    assert response.status_code == 200
    assert response.json()['count'] == 2
    assert [item['id'] for item in response.json()['results']] == [
        str(newer.id),
        str(older.id),
    ]


@pytest.mark.django_db
def test_get_coffee_pack_returns_pack(api_client):
    pack = CoffeePack.objects.create(
        name='Бразилия', roast_date=date(2026, 1, 19), opening_date=date(2026, 1, 20)
    )

    response = api_client.get(reverse('beans:coffee-pack-detail', kwargs={'pk': pack.id}))

    assert response.status_code == 200
    assert response.json()['id'] == str(pack.id)


@pytest.mark.django_db
def test_get_coffee_pack_returns_404_when_missing(api_client):
    response = api_client.get(reverse('beans:coffee-pack-detail', kwargs={'pk': uuid.uuid4()}))

    assert response.status_code == 404
    assert response.json()['code'] == 'coffee_pack_not_found'
