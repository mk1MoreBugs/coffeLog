# Схема БД строго по docs/database_schema.md.
# Таблицы: Pourings, CoffeePacks, WaterSource, Grinders, BrewLogs.

import uuid

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='CoffeePack',
            fields=[
                (
                    'id',
                    models.UUIDField(
                        default=uuid.uuid4,
                        editable=False,
                        primary_key=True,
                        serialize=False,
                    ),
                ),
                ('name', models.CharField(max_length=100, verbose_name='название')),
                ('roast_date', models.DateField(verbose_name='дата обжарки')),
                ('opening_date', models.DateField(verbose_name='дата вскрытия')),
                (
                    'descriptors',
                    models.JSONField(blank=True, null=True, verbose_name='дескрипторы'),
                ),
                (
                    'vendor',
                    models.CharField(
                        blank=True,
                        max_length=100,
                        null=True,
                        verbose_name='вендор',
                    ),
                ),
                (
                    'processing_method',
                    models.CharField(
                        blank=True,
                        max_length=100,
                        null=True,
                        verbose_name='обработка',
                    ),
                ),
                (
                    'act',
                    models.BooleanField(default=True, verbose_name='актуальность (act)'),
                ),
            ],
            options={
                'verbose_name': 'Пачка кофе',
                'verbose_name_plural': 'Пачки кофе',
                'db_table': 'CoffeePacks',
                'ordering': ['-roast_date'],
            },
        ),
        migrations.CreateModel(
            name='Grinder',
            fields=[
                (
                    'id',
                    models.UUIDField(
                        default=uuid.uuid4,
                        editable=False,
                        primary_key=True,
                        serialize=False,
                    ),
                ),
                ('name', models.CharField(max_length=100, verbose_name='название')),
                ('date', models.DateField(verbose_name='дата')),
                (
                    'act',
                    models.BooleanField(default=True, verbose_name='актуальность (act)'),
                ),
            ],
            options={
                'verbose_name': 'Кофемолка',
                'verbose_name_plural': 'Кофемолки',
                'db_table': 'Grinders',
                'ordering': ['-date'],
            },
        ),
        migrations.CreateModel(
            name='Pouring',
            fields=[
                (
                    'id',
                    models.UUIDField(
                        default=uuid.uuid4,
                        editable=False,
                        primary_key=True,
                        serialize=False,
                    ),
                ),
                ('datetime', models.DateTimeField(verbose_name='datetime')),
                (
                    'pour_number',
                    models.SmallIntegerField(verbose_name='номер вливания'),
                ),
                (
                    'pour_weight',
                    models.SmallIntegerField(verbose_name='вес вливания (г)'),
                ),
                ('start_time', models.TimeField(verbose_name='время начала')),
                (
                    'end_time',
                    models.TimeField(blank=True, null=True, verbose_name='время окончания'),
                ),
            ],
            options={
                'verbose_name': 'Вливание',
                'verbose_name_plural': 'Вливания',
                'db_table': 'Pourings',
                'ordering': ['-datetime'],
            },
        ),
        migrations.CreateModel(
            name='WaterSource',
            fields=[
                (
                    'id',
                    models.UUIDField(
                        default=uuid.uuid4,
                        editable=False,
                        primary_key=True,
                        serialize=False,
                    ),
                ),
                ('name', models.CharField(max_length=100, verbose_name='название')),
                ('date', models.DateField(verbose_name='дата')),
                (
                    'ppm',
                    models.DecimalField(
                        blank=True,
                        decimal_places=3,
                        max_digits=10,
                        null=True,
                        verbose_name='ppm',
                    ),
                ),
                (
                    'act',
                    models.BooleanField(default=True, verbose_name='актуальность (act)'),
                ),
            ],
            options={
                'verbose_name': 'Вода',
                'verbose_name_plural': 'Вода',
                'db_table': 'WaterSource',
                'ordering': ['-date'],
            },
        ),
        migrations.CreateModel(
            name='BrewLog',
            fields=[
                (
                    'id',
                    models.UUIDField(
                        default=uuid.uuid4,
                        editable=False,
                        primary_key=True,
                        serialize=False,
                    ),
                ),
                (
                    'datetime',
                    models.DateTimeField(verbose_name='время начала сессии'),
                ),
                (
                    'coffee_weight',
                    models.DecimalField(
                        decimal_places=3,
                        max_digits=10,
                        verbose_name='вес кофе (г)',
                    ),
                ),
                (
                    'water_weight',
                    models.DecimalField(
                        decimal_places=3,
                        max_digits=10,
                        verbose_name='вес воды (мл)',
                    ),
                ),
                (
                    'grind_clicks',
                    models.SmallIntegerField(verbose_name='помол (клики)'),
                ),
                (
                    'temperature_celsius',
                    models.SmallIntegerField(
                        blank=True,
                        null=True,
                        verbose_name='температура воды (°C)',
                    ),
                ),
                (
                    'total_time_brew',
                    models.TimeField(
                        blank=True,
                        null=True,
                        verbose_name='общее время пролива',
                    ),
                ),
                (
                    'acidity',
                    models.SmallIntegerField(
                        blank=True,
                        null=True,
                        verbose_name='кислотность',
                    ),
                ),
                (
                    'sweetness',
                    models.SmallIntegerField(
                        blank=True,
                        null=True,
                        verbose_name='сладость',
                    ),
                ),
                (
                    'bitterness',
                    models.SmallIntegerField(
                        blank=True,
                        null=True,
                        verbose_name='горечь',
                    ),
                ),
                (
                    'descriptors',
                    models.JSONField(blank=True, null=True, verbose_name='дескрипторы'),
                ),
                (
                    'comment',
                    models.TextField(blank=True, null=True, verbose_name='комментарий'),
                ),
                (
                    'coffee_pack',
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.PROTECT,
                        related_name='brew_logs',
                        to='coffeLog.coffeepack',
                        verbose_name='пачка кофе',
                    ),
                ),
                (
                    'grinder',
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.PROTECT,
                        related_name='brew_logs',
                        to='coffeLog.grinder',
                        verbose_name='кофемолка',
                    ),
                ),
                (
                    'pouring',
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.PROTECT,
                        related_name='brew_logs',
                        to='coffeLog.pouring',
                        verbose_name='вливание',
                    ),
                ),
                (
                    'water_source',
                    models.ForeignKey(
                        db_column='water_batch_id',
                        on_delete=django.db.models.deletion.PROTECT,
                        related_name='brew_logs',
                        to='coffeLog.watersource',
                        verbose_name='вода',
                    ),
                ),
            ],
            options={
                'verbose_name': 'Заваривание',
                'verbose_name_plural': 'Журнал завариваний',
                'db_table': 'BrewLogs',
                'ordering': ['-datetime'],
            },
        ),
    ]
