from rest_framework import serializers

from brews.models import BrewLog, Pouring


class BrewLogCreateSerializer(serializers.Serializer):
    datetime = serializers.DateTimeField()
    coffee_pack_id = serializers.UUIDField()
    water_source_id = serializers.UUIDField()
    coffee_weight = serializers.DecimalField(max_digits=10, decimal_places=3)
    water_weight = serializers.DecimalField(max_digits=10, decimal_places=3)
    grind_clicks = serializers.IntegerField()
    grinder_id = serializers.UUIDField(required=False, allow_null=True)
    temperature_celsius = serializers.IntegerField(required=False, allow_null=True)
    total_time_brew = serializers.TimeField(required=False, allow_null=True)
    acidity = serializers.IntegerField(required=False, allow_null=True)
    sweetness = serializers.IntegerField(required=False, allow_null=True)
    bitterness = serializers.IntegerField(required=False, allow_null=True)
    descriptors = serializers.JSONField(required=False, allow_null=True)
    comment = serializers.CharField(required=False, allow_blank=True, allow_null=True)


class BrewLogReadSerializer(serializers.ModelSerializer):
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


class PouringCreateSerializer(serializers.Serializer):
    brew_id = serializers.UUIDField()
    datetime = serializers.DateTimeField()
    pour_weight = serializers.IntegerField()
    start_time = serializers.TimeField()
    end_time = serializers.TimeField(required=False, allow_null=True)


class PouringReadSerializer(serializers.ModelSerializer):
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
