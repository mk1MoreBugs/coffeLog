from rest_framework import viewsets

from grinders.api.serializers import GrinderSerializer
from grinders.models import Grinder


class GrinderViewSet(viewsets.ModelViewSet):
    queryset = Grinder.objects.all()
    serializer_class = GrinderSerializer
