"""
Django модели Grinder (кофемолки) для coffeLog v6
"""

from django.db import models
from rest_framework import serializers
from datetime import date


class Grinder(models.Model):
    """Модель кофёмолки (Grinder)"""
    
    class Meta:
        app_label = 'coffee_log'
        db_table = 'grinders'
        
    # Основная информация
    name = models.CharField(
        max_length=100,
        verbose_name='Название',
        help_text='Название кофёмолки (напр. "Baratza Encore")'
    )
    
    date = models.DateField(verbose_name='Дата установки/калибровки')
    
    # Активность кофёмолки
    act = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        verbose_name='Активность'
    )
    
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Кодировка act: G=Green (свежая), M=Medium (обычная), F=Full (разовая)
    ACT_CHOICES = [
        ('G', 'Green - Свежая кофёмолка'),
        ('M', 'Medium - Обычная кофёмолка'),
        ('F', 'Full - Разовая кофёмолка'),
    ]
    
    def __str__(self):
        return f"{self.name} ({self.date})"
    
    def get_calibration_age_days(self, reference_date=None):
        """Дни с даты калибровки"""
        if reference_date is None:
            reference_date = date.today()
        try:
            return (reference_date - self.date).days
        except Exception:
            return 0


class GrinderSerializer(serializers.ModelSerializer):
    """Serialiser для Grinder"""
    
    class Meta:
        model = Grinder
        fields = '__all__'
