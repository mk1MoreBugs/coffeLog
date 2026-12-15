from rest_framework import serializers, viewsets
from coffeLog.models.grinders import Grinder


class GrinderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grinder
        fields = [
            'id', 'name', 'date', 'act'
        ]


class GrinderViewSet(viewsets.ModelViewSet):
    queryset = Grinder.objects.all()
    serializer_class = GrinderSerializer
