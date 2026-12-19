from rest_framework import serializers, viewsets
from coffeLog.services.coffee_service import CoffeePackService


class CoffeePackSerializer(serializers.ModelSerializer):
    class Meta:
        model = CoffeePack
        fields = [
            'id', 'name', 'roast_date', 'opening_date',
            'descriptors', 'vendor', 'processing_method',
            'act', 'comment'
        ]


class CoffeePackViewSet(viewsets.ModelViewSet):
    queryset = CoffeePack.objects.all()
    serializer_class = CoffeePackSerializer
    
    def create(self, request, *args, **kwargs):
        """Создание через сервисный слой"""
        try:
            data = {
                'name': self.context['request'].data.get('name'),
                'price': self.context['request'].data.get('price', 0.0),
                'description': self.context['request'].data.get('description', '')
            }
            coffee_pack = CoffeePackService.create_coffee_pack(**data)
            return super().create(request, *args, **kwargs)
        except ValueError as e:
            return Response({'error': str(e)}, status=400)
    
    def update(self, request, *args, **kwargs):
        """Обновление через сервисный слой"""
        try:
            data = {
                'name': self.context['request'].data.get('name'),
                'description': self.context['request'].data.get('description'),
            }
            coffee_pack = CoffeePackService.update_coffee_pack(kwargs['pk'], data)
            return super().update(request, *args, **kwargs)
        except ValueError as e:
            return Response({'error': str(e)}, status=400)
