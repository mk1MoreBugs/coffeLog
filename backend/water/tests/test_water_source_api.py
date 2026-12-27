import uuid
from datetime import date

import pytest
from django.urls import reverse

from water.models import WaterSource

WATER_PAYLOAD = {
    'name': 'Магнит Ручеёк',
    'date': '2025-12-01',
    'ppm': 50,
}


@pytest.mark.django_db
def test_create_water_source_saves_source(api_client):
    response = api_client.post(reverse('water:water-source-list'), WATER_PAYLOAD, format='json')

    assert response.status_code == 201
    assert response.json()['name'] == WATER_PAYLOAD['name']
    assert response.json()['ppm'] == 50
    source = WaterSource.objects.get(pk=response.json()['id'])
    assert source.date == date(2025, 12, 1)


@pytest.mark.django_db
def test_create_water_source_rejects_negative_ppm(api_client):
    payload = {**WATER_PAYLOAD, 'ppm': -1}

    response = api_client.post(reverse('water:water-source-list'), payload, format='json')

    assert response.status_code == 400
    assert response.json()['code'] == 'invalid_water_source'
    assert 'ppm' in response.json()['fields']
    assert WaterSource.objects.count() == 0


@pytest.mark.django_db
def test_list_water_sources_returns_paginated_sources(api_client):
    source = WaterSource.objects.create(name='Магнит Айсберг', date=date(2026, 1, 1), ppm=90)

    response = api_client.get(reverse('water:water-source-list'))

    assert response.status_code == 200
    assert response.json()['count'] == 1
    assert response.json()['results'][0]['id'] == str(source.id)


@pytest.mark.django_db
def test_get_water_source_returns_source(api_client):
    source = WaterSource.objects.create(name='Магнит Айсберг', date=date(2026, 1, 1), ppm=90)

    response = api_client.get(reverse('water:water-source-detail', kwargs={'pk': source.id}))

    assert response.status_code == 200
    assert response.json()['id'] == str(source.id)


@pytest.mark.django_db
def test_get_water_source_returns_404_when_missing(api_client):
    response = api_client.get(reverse('water:water-source-detail', kwargs={'pk': uuid.uuid4()}))

    assert response.status_code == 404
    assert response.json()['code'] == 'water_source_not_found'
