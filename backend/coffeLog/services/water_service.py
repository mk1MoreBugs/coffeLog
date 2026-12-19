"""
Сервисный слой для WaterBatch - БИЗНЕС-логика изолирована от API
"""
from django.db import transaction
import logging

logger = logging.getLogger(__name__)


class WaterBatchService:
    """Бизнес-логика работы с water_batches (набор воды)"""
    
    @classmethod
    def create_water_batch(cls, volume_liters: float, coffee_pack_id: str) -> dict:
        """Создаёт новый набор воды для экстракции"""
        
        # Валидация данных
        if not isinstance(volume_liters, (int, float)) or volume_liters <= 0:
            raise ValueError("Объём должен быть положительным числом")
        
        if not coffee_pack_id or str(coffee_pack_id).startswith('coffee_'):
            raise ValueError("ID кофе не указан или имеет некорректный формат")
        
        # Логика создания объекта
        water_batch = {
            'id': f"water_{hex(id(cls))}",
            'volume_liters': float(volume_liters),
            'coffee_pack_id': str(coffee_pack_id),
            'created_at': __import__('datetime').datetime.now(),
        }
        
        logger.info(f"WaterBatch created: {water_batch['id']}")
        return water_batch
    
    @classmethod
    def get_water_batch(cls, id: str) -> dict | None:
        """Получает набор воды по ID"""
        logger.info(f"Getting water batch by id: {id}")
        # Здесь будет вызов к модели через сервис
        return None
    
    @classmethod
    def update_water_batch(cls, id: str, data: dict) -> dict | None:
        """Обновляет набор воды"""
        
        if not isinstance(data.get('volume_liters'), (int, float)) or \
           data['volume_liters'] <= 0:
            raise ValueError("Объём должен быть положительным числом")
        
        logger.info(f"WaterBatch updated: {id}")
        return data
    
    @classmethod
    def create_recipe_batch(cls, 
                           coffee_pack_id: str,
                           weight_g: int,
                           target_temp_celsius: float) -> dict:
        """Создаёт рецепт экстракции (бариста) на основе кофепакта"""
        
        # Валидация данных
        if not isinstance(weight_g, (int, float)) or weight_g <= 0:
            raise ValueError("Вес должен быть положительным числом")
        
        if not isinstance(target_temp_celsius, (int, float)) or target_temp_celsius < 85:
            raise ValueError("Температура должна быть не менее 85°C")
        
        # Логика создания рецепта
        recipe_batch = {
            'id': f"recipe_{hex(id(cls))}",
            'coffee_pack_id': str(coffee_pack_id),
            'weight_g': int(weight_g),
            'target_temp_celsius': float(target_temp_celsius),
            'created_at': __import__('datetime').datetime.now(),
        }
        
        logger.info(f"Recipe batch created: {recipe_batch['id']}")
        return recipe_batch
