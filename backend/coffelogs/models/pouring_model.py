"""
Django модели Pouring (вливания) для coffeLog v6
"""

from django.db import models
from rest_framework import serializers
from datetime import datetime
import json


class Pouring(models.Model):
    """Модель вливания (Pouring)"""
    
    class Meta:
        app_label = 'coffee_log'
        db_table = 'pourings'
        
    # Основная информация об вливании
    datetime = models.DateTimeField(verbose_name='Дата и время', unique=True, editable=False)
    pour_number = models.IntegerField(verbose_name='Номер вливания', help_text="Например: 1 (болус)")
    
    is_bloom = models.BooleanField(
        verbose_name='Болус',
        default=False,
        help_text='Первое вливание для раскрытия кофе'
    )
    
    # Вес вливания (г)
    pour_weight = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Вес вливания',
        help_text='Масса налившейся воды (в граммах)'
    )
    
    start_time = models.DateTimeField(verbose_name='Старт вливания')
    end_time = models.DateTimeField(verbose_name='Финиш вливания')
    
    # Временная информация
    duration_minutes = models.CharField(
        blank=True,
        max_length=10,
        verbose_name='Длительность (мин)',
        help_text="Расчетное время: round(end_time - start_time)"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class DurationType(models.TextChoices):
        MANUAL = 'MANUAL', 'Ручное'
        CALCULATED = 'CALCULATED', 'Вычисленное'
    
    def __str__(self):
        return f"P-{self.id}: {self.pour_number} вл. ({self.datetime.strftime('%d.%m')})"
    
    def calculate_duration(self):
        """Расчет длительности вливания"""
        try:
            duration = (self.end_time - self.start_time).total_seconds() / 60
            return f"{int(duration)} min" if int(duration) >= 0 else ""
        except Exception:
            return ""


class PouringSerializer(serializers.ModelSerializer):
    """Serialiser для Pouring"""
    
    class Meta:
        model = Pouring
        fields = '__all__'
        
    def to_representation(self, instance):
        data = super().to_representation(instance)
        # Рассчитываем длительность если не задана
        if not data.get('duration_minutes'):
            try:
                duration = (instance.end_time - instance.start_time).total_seconds() / 60
                data['duration_minutes'] = int(abs(duration)) if duration >= 0 else ''
            except Exception:
                pass
        return data
    
    def validate_pour_weight(self, value):
        """Валидация веса вливания"""
        if not isinstance(value, (int, float)):
            raise serializers.ValidationError("Вес должен быть числом")
        if value <= 0:
            raise serializers.ValidationError("Вес не может быть отрицательным или нулевым")
        return value
