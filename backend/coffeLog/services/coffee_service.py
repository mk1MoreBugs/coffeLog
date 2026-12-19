"""
Сервисный слой для CoffeePack - БИЗНЕС-логика изолирована от API
"""
from django.db import transaction
import logging

logger = logging.getLogger(__name__)


class CoffeePackService:
    """Бизнес-логика работы с coffee_packs"""
    
    @classmethod
    def create_coffee_pack(cls, name: str, price: float, description: str) -> dict:
        """Создаёт новый пакет кофе с валидацией"""
        
        # Валидация данных
        if not name or not name.strip():
            raise ValueError("Название пакета не может быть пустым")
        
        if not isinstance(price, (int, float)) or price <= 0:
            raise ValueError("Цена должна быть положительным числом")
        
        # Логика создания объекта
        coffee_pack = {
            'id': f"coffee_{hex(id(cls))}",
            'name': name.strip(),
            'price': float(price),
            'description': description,
            'created_at': __import__('datetime').datetime.now(),
        }
        
        logger.info(f"CoffeePack created: {coffee_pack['id']}")
        return coffee_pack
    
    @classmethod
    def get_coffee_packs(cls) -> list:
        """Получает все пакеты кофе"""
        logger.info("Getting all coffee packs from service layer")
        # Здесь будет вызов к модели через сервис
        return []
    
    @classmethod
    def update_coffee_pack(cls, id: str, data: dict) -> dict:
        """Обновляет существующий пакет кофе"""
        
        # Валидация обновляемых данных
        for key in data:
            value = data[key]
            if isinstance(value, str) and len(value.strip()) == 0:
                raise ValueError(f"Пустое значение для поля: {key}")
        
        logger.info(f"CoffeePack updated: {id}")
        return data
    
    @classmethod
    @transaction.atomic
    def add_to_inventory(cls, pack_id: str, quantity: int) -> dict:
        """Добавляет кофе в склад с транзакционной безопасностью"""
        
        if not isinstance(quantity, (int, float)) or quantity <= 0:
            raise ValueError("Количество должно быть положительным числом")
        
        logger.info(f"Adding {quantity} units to pack {pack_id}")
        return {'status': 'success', 'pack_id': pack_id, 'quantity': quantity}
