from rest_framework import serializers

from grinders.models import Grinder


class GrinderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grinder
        fields = ['id', 'name', 'date', 'act']
