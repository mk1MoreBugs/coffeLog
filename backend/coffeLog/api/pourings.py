from rest_framework import serializers, viewsets

from coffeLog.models import Pouring


class PouringSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pouring
        fields = [
            'id',
            'datetime',
            'pour_number',
            'pour_weight',
            'start_time',
            'end_time',
        ]


class PouringViewSet(viewsets.ModelViewSet):
    queryset = Pouring.objects.all()
    serializer_class = PouringSerializer
