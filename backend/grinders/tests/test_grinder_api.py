import uuid
from datetime import date

import pytest
from django.urls import reverse

from grinders.models import Grinder


@pytest.mark.django_db
def test_create_grinder_saves_grinder(api_client):
    payload = {'name': 'timemore C2', 'date': '2025-12-01'}

    response = api_client.post(reverse('grinders:grinder-list'), payload, format='json')

    assert response.status_code == 201
    assert response.json()['name'] == 'timemore C2'
    grinder = Grinder.objects.get(pk=response.json()['id'])
    assert grinder.date == date(2025, 12, 1)


@pytest.mark.django_db
def test_list_grinders_returns_paginated_grinders(api_client):
    grinder = Grinder.objects.create(name='timemore C2', date=date(2025, 12, 1))

    response = api_client.get(reverse('grinders:grinder-list'))

    assert response.status_code == 200
    assert response.json()['count'] == 1
    assert response.json()['results'][0]['id'] == str(grinder.id)


@pytest.mark.django_db
def test_get_grinder_returns_grinder(api_client):
    grinder = Grinder.objects.create(name='timemore C2', date=date(2025, 12, 1))

    response = api_client.get(reverse('grinders:grinder-detail', kwargs={'pk': grinder.id}))

    assert response.status_code == 200
    assert response.json()['id'] == str(grinder.id)


@pytest.mark.django_db
def test_get_grinder_returns_404_when_missing(api_client):
    response = api_client.get(reverse('grinders:grinder-detail', kwargs={'pk': uuid.uuid4()}))

    assert response.status_code == 404
    assert response.json()['code'] == 'grinder_not_found'
