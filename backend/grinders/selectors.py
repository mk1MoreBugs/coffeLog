from uuid import UUID

from django.db.models import QuerySet

from common.errors import NotFoundError
from grinders.models import Grinder


def list_grinders() -> QuerySet[Grinder]:
    return Grinder.objects.order_by('-date', '-id')


def get_grinder_or_raise(*, grinder_id: UUID) -> Grinder:
    try:
        return Grinder.objects.get(pk=grinder_id)
    except Grinder.DoesNotExist:
        raise NotFoundError('grinder_not_found', 'Кофемолка не найдена') from None
