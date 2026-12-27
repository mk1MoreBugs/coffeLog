from uuid import UUID

from django.db.models import QuerySet

from beans.models import CoffeePack
from common.errors import NotFoundError


def list_coffee_packs() -> QuerySet[CoffeePack]:
    return CoffeePack.objects.order_by('-roast_date', '-id')


def get_coffee_pack_or_raise(*, pack_id: UUID) -> CoffeePack:
    try:
        return CoffeePack.objects.get(pk=pack_id)
    except CoffeePack.DoesNotExist:
        raise NotFoundError('coffee_pack_not_found', 'Пачка кофе не найдена') from None
