from uuid import UUID

from django.db.models import QuerySet

from brews.models import BrewLog, Pouring
from common.errors import NotFoundError


def list_brew_logs() -> QuerySet[BrewLog]:
    return BrewLog.objects.select_related('coffee_pack', 'water_source', 'grinder').order_by(
        '-datetime', '-id'
    )


def get_brew_log_or_raise(*, brew_id: UUID) -> BrewLog:
    try:
        return BrewLog.objects.select_related('coffee_pack', 'water_source', 'grinder').get(
            pk=brew_id
        )
    except BrewLog.DoesNotExist:
        raise NotFoundError('brew_log_not_found', 'Заваривание не найдено') from None


def list_pourings() -> QuerySet[Pouring]:
    return Pouring.objects.select_related('brew').order_by('-datetime', '-id')


def get_pouring_or_raise(*, pouring_id: UUID) -> Pouring:
    try:
        return Pouring.objects.select_related('brew').get(pk=pouring_id)
    except Pouring.DoesNotExist:
        raise NotFoundError('pouring_not_found', 'Вливание не найдено') from None
