# API будет переработан отдельно.
from rest_framework import serializers

from brews.models import BrewLog, Pouring


class BrewLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = BrewLog
        fields = [
            'id',
            'datetime',
            'coffee_pack',
            'water_source',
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


class PouringSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pouring
        fields = [
            'id',
            'brew',
            'datetime',
            'pour_weight',
            'start_time',
            'end_time',
        ]
