from uuid import UUID

from common.api.views import ListCreateView, RetrieveView
from grinders.api.serializers import GrinderCreateSerializer, GrinderReadSerializer
from grinders.models import Grinder
from grinders.selectors import get_grinder_or_raise, list_grinders
from grinders.services import create_grinder


class GrinderListCreateView(ListCreateView):
    list_items = staticmethod(list_grinders)
    create_item = staticmethod(create_grinder)
    read_serializer_class = GrinderReadSerializer
    create_serializer_class = GrinderCreateSerializer


class GrinderDetailView(RetrieveView):
    read_serializer_class = GrinderReadSerializer

    def get_item(self, pk: UUID) -> Grinder:
        return get_grinder_or_raise(grinder_id=pk)
