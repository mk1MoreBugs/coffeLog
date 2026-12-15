from rest_framework import serializers, viewsets
from coffeLog.models.water_batches import WaterBatch


class WaterBatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = WaterBatch
        fields = [
            'id', 'name', 'date', 'ppm', 'act'
        ]


class WaterBatchViewSet(viewsets.ModelViewSet):
    queryset = WaterBatch.objects.all()
    serializer_class = WaterBatchSerializer
