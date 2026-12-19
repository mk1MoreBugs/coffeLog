# Исправлено для запуска: ранее файл был привязан к WaterBatch и
# выдуманному сервису с полями volume_liters/coffee_pack_id.
# API будет переработан отдельно.
from rest_framework import serializers, viewsets

from coffeLog.models import WaterSource


class WaterSourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = WaterSource
        fields = ['id', 'name', 'date', 'ppm', 'act']


class WaterSourceViewSet(viewsets.ModelViewSet):
    queryset = WaterSource.objects.all()
    serializer_class = WaterSourceSerializer
