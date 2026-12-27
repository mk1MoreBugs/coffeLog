from rest_framework import serializers

from water.models import WaterSource


class WaterSourceCreateSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    date = serializers.DateField()
    ppm = serializers.IntegerField(required=False, allow_null=True)
    act = serializers.BooleanField(required=False, default=True)


class WaterSourceReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = WaterSource
        fields = [
            'id',
            'name',
            'date',
            'ppm',
            'act',
        ]
