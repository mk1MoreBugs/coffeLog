from uuid import UUID

from common.api.views import ListCreateView, RetrieveView
from water.api.serializers import WaterSourceCreateSerializer, WaterSourceReadSerializer
from water.models import WaterSource
from water.selectors import get_water_source_or_raise, list_water_sources
from water.services import create_water_source


class WaterSourceListCreateView(ListCreateView):
    list_items = staticmethod(list_water_sources)
    create_item = staticmethod(create_water_source)
    read_serializer_class = WaterSourceReadSerializer
    create_serializer_class = WaterSourceCreateSerializer


class WaterSourceDetailView(RetrieveView):
    read_serializer_class = WaterSourceReadSerializer

    def get_item(self, pk: UUID) -> WaterSource:
        return get_water_source_or_raise(water_id=pk)
