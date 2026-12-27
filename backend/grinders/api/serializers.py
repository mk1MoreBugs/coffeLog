from rest_framework import serializers

from grinders.models import Grinder


class GrinderCreateSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=100)
    date = serializers.DateField()
    act = serializers.BooleanField(required=False, default=True)


class GrinderReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grinder
        fields = [
            'id',
            'name',
            'date',
            'act',
        ]
