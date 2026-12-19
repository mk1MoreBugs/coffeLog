# Исправлено для запуска: ранее файл импортировал несуществующий сервис,
# не импортировал модель/Response и использовал поля price/description,
# которых нет в схеме. API будет переработан отдельно.
from rest_framework import serializers, viewsets

from coffeLog.models import CoffeePack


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


class CoffeePackViewSet(viewsets.ModelViewSet):
    queryset = CoffeePack.objects.all()
    serializer_class = CoffeePackSerializer
