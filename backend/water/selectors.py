from uuid import UUID

from django.db.models import QuerySet

from common.errors import NotFoundError
from water.models import WaterSource


def list_water_sources() -> QuerySet[WaterSource]:
    return WaterSource.objects.order_by('-date', '-id')


def get_water_source_or_raise(*, water_id: UUID) -> WaterSource:
    try:
        return WaterSource.objects.get(pk=water_id)
    except WaterSource.DoesNotExist:
        raise NotFoundError('water_source_not_found', 'Вода не найдена') from None
