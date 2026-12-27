from rest_framework import viewsets

from brews.api.serializers import BrewLogSerializer, PouringSerializer
from brews.models import BrewLog, Pouring


class BrewLogViewSet(viewsets.ModelViewSet):
    queryset = BrewLog.objects.all()
    serializer_class = BrewLogSerializer


class PouringViewSet(viewsets.ModelViewSet):
    queryset = Pouring.objects.all()
    serializer_class = PouringSerializer
