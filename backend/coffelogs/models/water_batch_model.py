"""
Django модели WaterBatch (вода) для coffeLog v6
"""

from django.db import models
from rest_framework import serializers
from datetime import date


class WaterBatch(models.Model):
    """Модель партии воды (WaterBatch)"""
    
    class Meta:
        app_label = 'coffee_log'
        db_table = 'waterbatches'
        
    # Основная информация
    name = models.CharField(
        max_length=100,
        verbose_name='Название',
        help_text='Название партии воды (напр. "Сухая вода")'
    )
    
    date = models.DateField(verbose_name='Дата использования')
    ppm = models.IntegerField(verbose_name='Проводимость (ppm)')
    
    # Активность воды
    act = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        verbose_name='Активность'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Кодировка act: G=Green (свежая), M=Medium (обычная), F=Full (разовая)
    ACT_CHOICES = [
        ('G', 'Green - Свежая вода'),
        ('M', 'Medium - Обычная вода'),
        ('F', 'Full - Разовая вода'),
    ]
    
    def __str__(self):
        return f"{self.name} ({self.date})"
    
    def get_age_days(self, reference_date=None):
        """Дни с даты использования"""
        if reference_date is None:
            reference_date = date.today()
        try:
            return (reference_date - self.date).days
        except Exception:
            return 0
    
    def calculate_quality(self):
        """Расчет качества воды на основе ppm и act"""
        quality_score = 0
        if self.ppm < 50 and 'F' in self.act:
            quality_score += 2
        elif self.ppm < 100:
            quality_score += 1
        if self.act == 'G':
            quality_score += 1
        
        if quality_score >= 4:
            return 'Excellent'
        elif quality_score >= 3:
            return 'Good'
        else:
            return 'Medium'


class WaterBatchSerializer(serializers.ModelSerializer):
    """Serialiser для WaterBatch"""
    
    class Meta:
        model = WaterBatch
        fields = '__all__'
