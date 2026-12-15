from rest_framework import serializers, viewsets
from coffeLog.models.coffee_packs import CoffeePack


class CoffeePackSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoffeePack
        fields = [
            'id', 'name', 'roast_date', 'opening_date',
            'descriptors', 'vendor', 'processing_method',
            'act', 'comment'
        ]


class CoffeePackViewSet(viewsets.ModelViewSet):
    queryset = CoffeePack.objects.all()
    serializer_class = CoffeePackSerializer
