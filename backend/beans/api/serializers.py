from rest_framework import serializers

from beans.models import CoffeePack


class CoffeePackSerializer(serializers.ModelSerializer):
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
