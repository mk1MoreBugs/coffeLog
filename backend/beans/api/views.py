from rest_framework import viewsets

from beans.api.serializers import CoffeePackSerializer
from beans.models import CoffeePack


class CoffeePackViewSet(viewsets.ModelViewSet):
    queryset = CoffeePack.objects.all()
    serializer_class = CoffeePackSerializer
