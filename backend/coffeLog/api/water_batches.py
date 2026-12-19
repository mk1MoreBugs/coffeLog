from rest_framework import serializers, viewsets
from coffeLog.services.water_service import WaterBatchService


class WaterBatchSerializer(serializers.ModelSerializer):
    class Meta:
        model = WaterBatch
        fields = [
            'id', 'name', 'date', 'ppm', 'act'
        ]


class WaterBatchViewSet(viewsets.ModelViewSet):
    queryset = WaterBatch.objects.all()
    serializer_class = WaterBatchSerializer
    
    def create(self, request, *args, **kwargs):
        """Создание через сервисный слой"""
        try:
            data = {
                'volume_liters': self.context['request'].data.get('volume_liters', 1.0),
                'coffee_pack_id': self.context['request'].data.get('coffee_pack_id')
            }
            water_batch = WaterBatchService.create_water_batch(**data)
            return super().create(request, *args, **kwargs)
        except ValueError as e:
            return Response({'error': str(e)}, status=400)
    
    def update(self, request, *args, **kwargs):
        """Обновление через сервисный слой"""
        try:
            data = {
                'volume_liters': self.context['request'].data.get('volume_liters'),
                'coffee_pack_id': self.context['request'].data.get('coffee_pack_id'),
            }
            water_batch = WaterBatchService.update_water_batch(kwargs['pk'], data)
            return super().update(request, *args, **kwargs)
        except ValueError as e:
            return Response({'error': str(e)}, status=400)
