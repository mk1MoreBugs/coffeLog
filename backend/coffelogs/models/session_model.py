"""
Django модели Session (сессия приготовления) для coffeLog v6
"""

from django.db import models
from rest_framework import serializers
from datetime import datetime, date


class Session(models.Model):
    """Модель сессии приготовления (Session)"""
    
    class Meta:
        app_label = 'coffee_log'
        db_table = 'sessions'
        
    # Основная информация о сессии
    datetime = models.DateTimeField(verbose_name='Дата и время', unique=True, editable=False)
    coffee_pack_id = models.IntegerField(
        verbose_name='Пачка кофе',
        help_text='ID пачки кофе (CoffeePack)'
    )
    
    water_batch_id = models.IntegerField(
        verbose_name='Партия воды',
        help_text='ID партии воды (WaterBatch)'
    )
    
    # Номер вливания в сессии
    pour_number = models.IntegerField(
        default=1,
        blank=False,
        editable=False,
        verbose_name='Номер вливания'
    )
    
    # Вес кофе и воды
    coffee_weight = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Вес кофе',
        help_text='Масса зерен (в граммах)'
    )
    
    water_weight = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Вес воды',
        help_text='Общий вес налитой воды (в граммах)'
    )
    
    # Параметры помола и кофёмолки
    grind_size = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        verbose_name='Размер помола'
    )
    
    grinder_id = models.IntegerField(
        blank=True,
        null=True,
        editable=False,
        verbose_name='Кофёмолка',
        help_text='ID кофёмолки (Grinder)'
    )
    
    # Температура и время
    temperature_celsius = models.DecimalField(
        max_digits=5,
        decimal_places=1,
        verbose_name='Температура воды',
        help_text='Температура заваривания (°C)'
    )
    
    total_time_minutes = models.IntegerField(
        verbose_name='Общее время приготовления',
        help_text='Время от начала до конца (в минутах)'
    )
    
    # Вкусы
    acidity = models.IntegerField(
        default=0,
        blank=False,
        editable=False,
        verbose_name='Кислотность',
        help_text='Оценка 1-5 (больше лучше)'
    )
    
    sweetness = models.IntegerField(
        default=0,
        blank=False,
        editable=False,
        verbose_name='Сладость',
        help_text='Оценка 1-5 (больше лучше)'
    )
    
    bitterness = models.IntegerField(
        default=0,
        blank=False,
        editable=False,
        verbose_name='Горечь',
        help_text='Оценка 1-5 (меньше лучше для light roast, больше для dark)'
    )
    
    # Дескрипторы сессии
    descriptors = models.JSONField(
        blank=True,
        null=True,
        default=list,
        verbose_name='Дескрипторы',
        help_text='Массив дескрипторов: ["Fruity", "Caramel", "Chewy"]'
    )
    
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Кодировка act: G=Green (свежая), M=Medium (обычная), F=Full (разовая)
    ACT_CHOICES = [
        ('G', 'Green - Свежесть'),
        ('M', 'Medium - Обычное'),
        ('F', 'Full - Разовая сессия'),
    ]
    
    def __str__(self):
        return f"Session {self.id} - {self.coffee_pack_id}/{self.water_batch_id}"
    
    # Методы
    
    def calculate_brew_ratio(self):
        """Расчет brew ratio (вода/кофе)"""
        try:
            ratio = self.water_weight / self.coffee_weight if self.coffee_weight > 0 else 0
            return f"{ratio:.1f}"
        except Exception:
            return ""
    
    def calculate_brew_rate(self):
        """Расчет brew rate (г/мин)"""
        try:
            time = datetime.timedelta(minutes=self.total_time_minutes) if self.total_time_minutes > 0 else None
            if time:
                rate = self.water_weight / time.total_seconds() * 60
                return f"{rate:.1f} г/мин"
            return ""
        except Exception:
            return ""
    
    def calculate_freshness(self):
        """Расчет свежести на основе дня обжарки пачки кофе"""
        try:
            coffee_pack = CoffeePack.objects.get(id=self.coffee_pack_id)
            days_since_roast = (date.today() - coffee_pack.roast_date).days
            
            if days_since_roast <= 7:
                return 'Fresh'
            elif days_since_roast <= 21:
                return 'Medium'
            else:
                return 'Old'
        except Exception:
            return 'Unknown'


class SessionPouring(models.Model):
    """Модель связи сессия-вливание (SessionPouring)"""
    
    class Meta:
        app_label = 'coffee_log'
        db_table = 'sessionpourings'
        
    session_id = models.IntegerField(
        verbose_name='Сессия',
        help_text='ID сессии (Session)',
        on_delete=models.CASCADE
    )
    
    pour_number = models.IntegerField(
        default=1,
        blank=False,
        editable=False,
        verbose_name='Номер вливания'
    )
    
    act = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        verbose_name='Активность'
    )
    
    # Кодировка act: G=Green (свежая), M=Medium (обычная), F=Full (разовая)
    ACT_CHOICES = [
        ('G', 'Green - Свежесть'),
        ('M', 'Medium - Обычное'),
        ('F', 'Full - Разовое вливание'),
    ]
    
    # Чужие ключи
    class Meta:
        unique_together = ['session_id', 'pour_number']
    
    def __str__(self):
        return f"SessionPouring {self.id}: Session {self.session_id}, Pour {self.pour_number}"


class SessionSerializer(serializers.ModelSerializer):
    """Serialiser для Session"""
    
    class Meta:
        model = Session
        fields = '__all__'
        
    def validate_coffee_weight(self, value):
        if not isinstance(value, (int, float)):
            raise serializers.ValidationError("Вес кофе должен быть числом")
        if value <= 0:
            raise serializers.ValidationError("Вес не может быть отрицательным или нулевым")
        return value
    
    def validate_water_weight(self, value):
        if not isinstance(value, (int, float)):
            raise serializers.ValidationError("Вес воды должен быть числом")
        if value <= 0:
            raise serializers.ValidationError("Вес не может быть отрицательным или нулевым")
        return value


class SessionPouringSerializer(serializers.ModelSerializer):
    """Serialiser для SessionPouring"""
    
    class Meta:
        model = SessionPouring
        fields = '__all__'
