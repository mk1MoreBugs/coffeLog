# CoffeLog Database Schema

## Таблицы

### 1. Pourings — Вливания
| Поле | Тип | Описание |
|------|-----|----------|
| id | UUID PRIMARY KEY | - |
| datetime | TIMESTAMP WITH TIME ZONE | Время записи вливании |
| pour_number | smallint | Номер вливания (1, 2, 3...) |
| pour_weight | smallint | Вес вливания в граммах |
| start_time | TIME NOT NULL | HH:MM (время начала) |
| end_time | TIME | HH:MM (время окончания) |

### 2. CoffeePacks — Пачки кофе
| Поле | Тип | Описание |
|------|-----|----------|
| id | UUID PRIMARY KEY | - |
| name | VARCHAR(100) | Название пачки |
| roast_date | DATE | Дата обжарки |
| opening_date | DATE | Дата вскрытия |
| descriptors | JSON | Ароматы, вкусы, ноты |
| vendor | VARCHAR(100) | Вендор производитель |
| processing_method | VARCHAR(100) | washed, natural, honey и т.д. |
| act | BOOLEAN NOT NULL DEFAULT TRUE | Актуальность (true/false, не активность!) |

### 3. WaterSource — Вода
| Поле | Тип | Описание |
|------|-----|----------|
| id | UUID PRIMARY KEY | - |
| name | VARCHAR(100) | Название воды |
| date | DATE | Дата |
| ppm | DECIMAL(10,3) | Проводимость PPM |
| act | BOOLEAN NOT NULL DEFAULT TRUE | Актуальность (true/false) |

### 4. Grinders — Кофемолки
| Поле | Тип | Описание |
|------|-----|----------|
| id | UUID PRIMARY KEY | - |
| name | VARCHAR(100) | Название кофемолки |
| date | DATE | Дата установки/обслуживания |
| act | BOOLEAN NOT NULL DEFAULT TRUE | Актуальность (true/false) |

### 5. BrewLogs — журнал завариваний
| Поле | Тип | Описание |
|------|-----|----------|
| id | UUID PRIMARY KEY | - |
| datetime | TIMESTAMP WITH TIME ZONE | Время начала сессии |
| coffee_pack_id | UUID FK → CoffeePacks | ID пачки кофе |
| water_batch_id | UUID FK → WaterSource | ID воды |
| pouring_id | UUID FK → Pourings | ID вливания |
| coffee_weight | DECIMAL(10,3) | Вес кофе грамм |
| water_weight | DECIMAL(10,3) | Вес воды мл |
| grind_clicks | smallint | Помол (20, 21, 22 и т.д.) |
| grinder_id | UUID FK → Grinders | ID кофемолки |
| temperature_celsius | smallint | Температура воды °C |
| total_time_brew | TIME | Общее время пролива мин |
| acidity | smallint | Кислотность |
| sweetness | smallint | Сладость |
| bitterness | smallint | Горечь |
| descriptors | JSON | Дескрипторы |
| comment | TEXT | Комментарий |
