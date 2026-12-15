"""
Django модели CoffeePack (пачки кофе) для coffeLog v6
"""

from django.db import models
from rest_framework import serializers
from datetime import date


class CoffeePack(models.Model):
    """Модель пачки кофе (CoffeePack)"""
    
    class Meta:
        app_label = 'coffee_log'
        db_table = 'coffeepacks'
        
    # Основная информация
    name = models.CharField(
        max_length=100,
        verbose_name='Название',
        help_text='Название пачки кофе (напр. Ethiopia Yirgacheffe)'
    )
    
    roast_date = models.DateField(verbose_name='Дата обжарки')
    opening_date = models.DateField(
        verbose_name='Дата открытия пакетика',
        help_text='Когда был открыт пакетик'
    )
    
    # Обработка и производитель
    descriptors = models.JSONField(
        blank=True,
        null=True,
        default=list,
        verbose_name='Дескрипторы',
        help_text='Массив дескрипторов: ["Fruity", "Floral", "Nutty"]'
    )
    
    vendor = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name='Производитель/продавец'
    )
    
    processing_method = models.CharField(
        max_length=50,
        blank=True,
        null=True,
        verbose_name='Метод обработки',
        help_text='Например: Washed, Natural, Honey'
    )
    
    act = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        verbose_name='Активность (act)'
    )
    
    # Расширенные поля
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Кодировка act: G=Green (свежий), M=Medium (обычная), F=Full (разовая)
    ACT_CHOICES = [
        ('G', 'Green - Свежая пачка'),
        ('M', 'Medium - Обычная пачка'),
        ('F', 'Full - Разовая пачка'),
    ]
    
    def __str__(self):
        return f"{self.name} ({self.roast_date})"
    
    def get_total_opening_days(self):
        """Получить общее количество дней с открытия"""
        try:
            return (date.today() - self.opening_date).days
        except Exception:
            return 0
    
    def get_age_days(self, reference_date=None):
        """Дни обжарки-данные"""
        if reference_date is None:
            reference_date = date.today()
        try:
            return (reference_date - self.roast_date).days
        except Exception:
            return 0
    
    def calculate_freshness(self):
        """Расчет свежести на основе дня обжарки"""
        try:
            days_since_roast = (date.today() - self.roast_date).days
            if days_since_roast <= 7:
                return 'Fresh'
            elif days_since_roast <= 21:
                return 'Medium'
            else:
                return 'Old'
        except Exception:
            return 'Unknown'


class CoffeePackSerializer(serializers.ModelSerializer):
    """Serialiser для CoffeePack"""
    
    class Meta:
        model = CoffeePack
        fields = '__all__'

