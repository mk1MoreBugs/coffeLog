from rest_framework import serializers

from beans.models import CoffeePack


class CoffeePackCreateSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    roast_date = serializers.DateField()
    opening_date = serializers.DateField()
    descriptors = serializers.JSONField(required=False, allow_null=True)
    vendor = serializers.CharField(
        max_length=100, required=False, allow_blank=True, allow_null=True
    )
    processing_method = serializers.CharField(
        max_length=100, required=False, allow_blank=True, allow_null=True
    )
    act = serializers.BooleanField(required=False, default=True)


class CoffeePackReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoffeePack
        fields = [
            'id',
            'name',
            'roast_date',
            'opening_date',
            'descriptors',
            'vendor',
            'processing_method',
            'act',
        ]
