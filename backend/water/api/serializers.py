from rest_framework import serializers

from water.models import WaterSource


class WaterSourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = WaterSource
        fields = ['id', 'name', 'date', 'ppm', 'act']
