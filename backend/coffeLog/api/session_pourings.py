from rest_framework import serializers, viewsets
from coffeLog.models.session_pourings import SessionPouring


class SessionPouringSerializer(serializers.ModelSerializer):
    session = serializers.PrimaryKeyRelatedField(read_only=True)
    pouring = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = SessionPouring
        fields = [
            'id', 'session', 'pouring', 'act'
        ]


class SessionPouringViewSet(viewsets.ModelViewSet):
    queryset = SessionPouring.objects.all()
    serializer_class = SessionPouringSerializer
