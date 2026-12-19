"""
Сервисный слой для Session - БИЗНЕС-логика изолирована от API
"""
from django.db import transaction, connection
import logging

logger = logging.getLogger(__name__)


class SessionService:
    """Бизнес-логика работы с Session (сессия пользователя)"""
    
    @classmethod
    def create_session(cls, user_id: str, device_type: str) -> dict:
        """Создаёт новую сессию"""
        
        # Валидация данных
        if not user_id or str(user_id).startswith('user_'):
            raise ValueError("ID пользователя не указан или имеет некорректный формат")
        
        if not device_type or device_type not in ['app', 'web', 'mobile']:
            raise ValueError(f"Недопустимый тип устройства: {device_type}")
        
        # Логика создания сессии
        session = {
            'id': f"session_{hex(id(cls))}",
            'user_id': str(user_id),
            'device_type': str(device_type).lower(),
            'created_at': __import__('datetime').datetime.now(),
            'expires_at': __import__('datetime').datetime.now() + __import__('timedelta').timedelta(hours=24),
        }
        
        logger.info(f"Session created: {session['id']}")
        return session
    
    @classmethod
    def get_session(cls, id: str) -> dict | None:
        """Получает сессию по ID"""
        logger.info(f"Getting session by id: {id}")
        # Здесь будет вызов к модели через сервис
        return None
    
    @classmethod
    def update_session(cls, id: str, data: dict) -> dict | None:
        """Обновляет сессию"""
        
        if not isinstance(data.get('expires_at'), __import__('datetime').datetime.datetime):
            raise ValueError("Должна быть указана дата истечения")
        
        logger.info(f"Session updated: {id}")
        return data
    
    @classmethod
    def create_barista_session(cls, 
                               user_id: str,
                               specialty: str,
                               experience_years: int) -> dict:
        """Создаёт сессию бариста для записи на курс"""
        
        # Валидация данных
        if not isinstance(experience_years, (int, float)) or experience_years < 0:
            raise ValueError("Опыт должен быть не менее 0 лет")
        
        if not specialty or specialty.strip() == '':
            raise ValueError("Специальность не указана")
        
        # Логика создания бариста сессии
        barista_session = {
            'id': f"barista_{hex(id(cls))}",
            'user_id': str(user_id),
            'specialty': specialty.strip(),
            'experience_years': int(experience_years),
            'created_at': __import__('datetime').datetime.now(),
        }
        
        logger.info(f"Barista session created: {barista_session['id']}")
        return barista_session
    
    @classmethod
    @transaction.atomic
    def complete_barista_course(cls, course_id: str) -> dict:
        """Завершает курс бариста с транзакционной безопасностью"""
        
        logger.info(f"Completing barista course: {course_id}")
        
        # Здесь будет транзакционная логика завершения курса
        return {'status': 'completed', 'course_id': course_id}
