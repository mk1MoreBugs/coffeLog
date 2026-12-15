# CoffeLog Database Schema v6.0

## Таблицы

### 1. Pourings — Вливания
| Поле | Тип | Описание |
|------|-----|----------|
| id | UUID PRIMARY KEY | - |
| datetime | TIMESTAMP WITH TIME ZONE | Время записи вливании |
| pour_number | INTEGER UNIQUE | Номер вливания (1, 2, 3...) |
| is_bloom | BOOLEAN DEFAULT FALSE | Bloom phase? |
| pour_weight | DECIMAL(10,3) | Вес вливания в граммах |
| start_time | TIME NOT NULL | HH:MM (время начала) |
| end_time | TIME | HH:MM (время окончания) |

### 2. CoffeePacks — Пачки кофе
| Поле | Тип | Описание |
|------|-----|----------|
| id | UUID PRIMARY KEY | - |
| name | VARCHAR(100) | Название пачки |
| roast_date | DATE | Дата обжарки |
| opening_date | DATE | Дата вскрытия |
| descriptors | TEXT/JSON | Ароматы, вкусы, ноты |
| vendor | VARCHAR(100) | Вендор производитель |
| processing_method | VARCHAR(100) | washed, natural, honey и т.д. |
| act | BOOLEAN NOT NULL | Актуальность (true/false, не активность!) |
| comment | TEXT | Комментарий |

### 3. WaterBatches — Вода
| Поле | Тип | Описание |
|------|-----|----------|
| id | UUID PRIMARY KEY | - |
| name | VARCHAR(100) | Название воды |
| date | DATE | Дата |
| ppm | DECIMAL(10,3) | Проводимость PPM |
| act | BOOLEAN NOT NULL | Актуальность (true/false) |

### 4. Grinders — Кофемолки
| Поле | Тип | Описание |
|------|-----|----------|
| id | UUID PRIMARY KEY | - |
| name | VARCHAR(100) | Название кофемолки |
| date | DATE | Дата установки/обслуживания |
| act | BOOLEAN NOT NULL | Актуальность (true/false) |

### 5. Sessions — Сессии приготовления
| Поле | Тип | Описание |
|------|-----|----------|
| id | UUID PRIMARY KEY | - |
| datetime | TIMESTAMP WITH TIME ZONE | Время начала сессии |
| coffee_pack_id | UUID FK → CoffeePacks | ID пачки кофе |
| water_batch_id | UUID FK → WaterBatches | ID воды |
| pour_number | INTEGER | Номер вливания (1, 2...) |
| coffee_weight | DECIMAL(10,3) | Вес кофе грамм |
| water_weight | DECIMAL(10,3) | Вес воды мл |
| grind_size | VARCHAR(50) | Помол (fine, medium, coarse и т.д.) |
| grinder_id | UUID FK → Grinders | ID кофемолки |
| temperature_celsius | DECIMAL(5,2) | Температура воды °C |
| total_time_minutes | INTEGER | Общее время пролива мин |
| acidity | VARCHAR(50) | Кислотность |
| sweetness | VARCHAR(50) | Сладость |
| bitterness | VARCHAR(50) | Горечь |
| descriptors | TEXT/JSON | Вкусные изменения |
| comment | TEXT | Комментарий |

### 6. SessionPourings — Связь сессия-вливание
| Поле | Тип | Описание |
|------|-----|----------|
| id | UUID PRIMARY KEY | - |
| session_id | UUID FK → Sessions | ID сессии |
| pouring_id | UUID FK → Pourings | ID вливания (вместо pour_number) |

## Диаграмма БД

См. файл `database_schema.mermaid` для визуальной схемы.
