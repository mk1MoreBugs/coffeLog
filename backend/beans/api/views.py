from uuid import UUID

from beans.api.serializers import CoffeePackCreateSerializer, CoffeePackReadSerializer
from beans.models import CoffeePack
from beans.selectors import get_coffee_pack_or_raise, list_coffee_packs
from beans.services import create_coffee_pack
from common.api.views import ListCreateView, RetrieveView


class CoffeePackListCreateView(ListCreateView):
    list_items = staticmethod(list_coffee_packs)
    create_item = staticmethod(create_coffee_pack)
    read_serializer_class = CoffeePackReadSerializer
    create_serializer_class = CoffeePackCreateSerializer


class CoffeePackDetailView(RetrieveView):
    read_serializer_class = CoffeePackReadSerializer

    def get_item(self, pk: UUID) -> CoffeePack:
        return get_coffee_pack_or_raise(pack_id=pk)
