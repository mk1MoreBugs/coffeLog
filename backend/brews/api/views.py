from uuid import UUID

from brews.api.serializers import (
    BrewLogCreateSerializer,
    BrewLogReadSerializer,
    PouringCreateSerializer,
    PouringReadSerializer,
)
from brews.models import BrewLog, Pouring
from brews.selectors import (
    get_brew_log_or_raise,
    get_pouring_or_raise,
    list_brew_logs,
    list_pourings,
)
from brews.services import create_brew_log, create_pouring
from common.api.views import ListCreateView, RetrieveView


class BrewLogListCreateView(ListCreateView):
    list_items = staticmethod(list_brew_logs)
    create_item = staticmethod(create_brew_log)
    read_serializer_class = BrewLogReadSerializer
    create_serializer_class = BrewLogCreateSerializer


class BrewLogDetailView(RetrieveView):
    read_serializer_class = BrewLogReadSerializer

    def get_item(self, pk: UUID) -> BrewLog:
        return get_brew_log_or_raise(brew_id=pk)


class PouringListCreateView(ListCreateView):
    list_items = staticmethod(list_pourings)
    create_item = staticmethod(create_pouring)
    read_serializer_class = PouringReadSerializer
    create_serializer_class = PouringCreateSerializer


class PouringDetailView(RetrieveView):
    read_serializer_class = PouringReadSerializer

    def get_item(self, pk: UUID) -> Pouring:
        return get_pouring_or_raise(pouring_id=pk)
