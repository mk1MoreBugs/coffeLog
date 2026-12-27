from rest_framework import viewsets

from water.api.serializers import WaterSourceSerializer
from water.models import WaterSource


class WaterSourceViewSet(viewsets.ModelViewSet):
    queryset = WaterSource.objects.all()
    serializer_class = WaterSourceSerializer
