from rest_framework import serializers, viewsets
from coffeLog.models.sessions import Session
from coffeLog.api.coffee_packs import CoffeePackSerializer
from coffeLog.api.water_batches import WaterBatchSerializer
from coffeLog.api.grinders import GrinderSerializer


class SessionSerializer(serializers.ModelSerializer):
    coffee_pack = CoffeePackSerializer(read_only=True)
    water_batch = WaterBatchSerializer(read_only=True)
    grinder = GrinderSerializer(read_only=True)

    class Meta:
        model = Session
        fields = [
            'id', 'datetime', 'coffee_pack', 'water_batch',
            'pour_number', 'coffee_weight', 'water_weight',
            'grind_size', 'grinder', 'temperature_celsius',
            'total_time_minutes', 'acidity', 'sweetness',
            'bitterness', 'descriptors', 'comment'
        ]


class SessionViewSet(viewsets.ModelViewSet):
    queryset = Session.objects.all()
    serializer_class = SessionSerializer
