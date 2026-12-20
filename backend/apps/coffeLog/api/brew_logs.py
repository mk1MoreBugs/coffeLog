# Создано для запуска вместо Session/SessionPouring: по docs/database_schema.md
# используется таблица BrewLogs с FK pouring_id. API будет переработан отдельно.
from rest_framework import serializers, viewsets

from coffeLog.models import BrewLog


class BrewLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = BrewLog
        fields = [
            'id',
            'datetime',
            'coffee_pack',
            'water_source',
            'pouring',
            'coffee_weight',
            'water_weight',
            'grind_clicks',
            'grinder',
            'temperature_celsius',
            'total_time_brew',
            'acidity',
            'sweetness',
            'bitterness',
            'descriptors',
            'comment',
        ]


class BrewLogViewSet(viewsets.ModelViewSet):
    queryset = BrewLog.objects.all()
    serializer_class = BrewLogSerializer
