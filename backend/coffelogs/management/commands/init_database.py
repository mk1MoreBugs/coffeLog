#!/usr/bin/env python
"""
Инициализация базы данных для coffeLog v6

Эта команда создаёт все необходимые таблицы и индексы для кофейного журнала.
Используйте: python manage.py init_database
"""

from django.core.management.base import BaseCommand
from django.db import connection


class Command(BaseCommand):
    help = 'Создаёт структуру базы данных для coffeLog v6'

    def add_arguments(self, parser):
        parser.add_argument(
            '--dry-run',
            action='store_true',
            default=False,
            help='Показывает изменения без выполнения (DEBUG только)'
        )

    def handle(self, *args, **options):
        dry_run = options['dry_run']
        
        self.execute_create_tables(dry_run)

    def execute_create_tables(self, dry_run):
        """Создаёт таблицы для coffeLog v6"""
        
        sql_statements = []

        # 1. Таблица pourings (вливания)
        pourings_sql = """
        CREATE TABLE IF NOT EXISTS "pourings" (
            id SERIAL PRIMARY KEY,
            datetime TIMESTAMP NOT NULL,
            pour_number INTEGER NOT NULL,
            is_bloom BOOLEAN NOT NULL DEFAULT FALSE,
            pour_weight DECIMAL(10,2) NOT NULL,
            start_time TIMESTAMP NOT NULL,
            end_time TIMESTAMP NOT NULL,
            created_at TIMESTAMP DEFAULT NOW()
        );
        """
        sql_statements.append(pourings_sql)

        # 2. Таблица coffeePacks (пачки кофе)
        coffeepacks_sql = """
        CREATE TABLE IF NOT EXISTS "coffeepacks" (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            roast_date DATE NOT NULL,
            opening_date DATE NOT NULL,
            descriptors TEXT[],
            vendor VARCHAR(100),
            processing_method VARCHAR(50),
            act VARCHAR(20),
            comment TEXT,
            created_at TIMESTAMP DEFAULT NOW()
        );

        CREATE INDEX IF NOT EXISTS idx_coffeePacks_opening_date ON "coffeepacks" (opening_date DESC);
        CREATE INDEX IF NOT EXISTS idx_coffeePacks_processing_method ON "coffeepacks" (processing_method);
        """
        sql_statements.append(coffeepacks_sql)

        # 3. Таблица waterBatches (вода)
        waterbatches_sql = """
        CREATE TABLE IF NOT EXISTS "waterbatches" (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            date DATE NOT NULL,
            ppm INTEGER NOT NULL,
            act VARCHAR(20),
            created_at TIMESTAMP DEFAULT NOW()
        );

        CREATE INDEX IF NOT EXISTS idx_waterBatches_date ON "waterbatches" (date DESC);
        """
        sql_statements.append(waterbatches_sql)

        # 4. Таблица grinders (кофемолки)
        grinders_sql = """
        CREATE TABLE IF NOT EXISTS "grinders" (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            date DATE NOT NULL,
            act VARCHAR(20),
            comment TEXT,
            created_at TIMESTAMP DEFAULT NOW()
        );

        CREATE INDEX IF NOT EXISTS idx_grinders_date ON "grinders" (date DESC);
        """
        sql_statements.append(grinders_sql)

        # 5. Таблица sessions (сессии приготовления)
        sessions_sql = """
        CREATE TABLE IF NOT EXISTS "sessions" (
            id SERIAL PRIMARY KEY,
            datetime TIMESTAMP NOT NULL,
            coffee_pack_id INTEGER NOT NULL,
            water_batch_id INTEGER NOT NULL,
            pour_number INTEGER NOT NULL DEFAULT 1,
            coffee_weight DECIMAL(10,2) NOT NULL,
            water_weight DECIMAL(10,2) NOT NULL,
            grind_size VARCHAR(50),
            grinder_id INTEGER,
            temperature_celsius DECIMAL(5,1) NOT NULL,
            total_time_minutes INTEGER NOT NULL,
            acidity INTEGER NOT NULL DEFAULT 0,
            sweetness INTEGER NOT NULL DEFAULT 0,
            bitterness INTEGER NOT NULL DEFAULT 0,
            descriptors TEXT[],
            comment TEXT,
            created_at TIMESTAMP DEFAULT NOW()
        );

        CREATE INDEX IF NOT EXISTS idx_sessions_datetime ON "sessions" (datetime DESC);
        CREATE INDEX IF NOT EXISTS idx_sessions_coffee_pack_id ON "sessions" (coffee_pack_id);
        CREATE INDEX IF NOT EXISTS idx_sessions_water_batch_id ON "sessions" (water_batch_id);
        CREATE INDEX IF NOT EXISTS idx_sessions_grinder_id ON "sessions" (grinder_id);

        -- Функция для получения следующего номера вливания в сессию
        CREATE OR REPLACE FUNCTION get_unique_pouring_number_for_session(p_session_id INTEGER)
        RETURNS INTEGER
        AS $$
        BEGIN
            RETURN COALESCE((SELECT COALESCE(MAX(pouring_number), 0) + 1 
                            FROM "sessions" WHERE id = p_session_id), 1);
        END;
        $$ LANGUAGE plpgsql;
        """
        sql_statements.append(sessions_sql)

        # 6. Таблица sessionPourings (связь сессия-вливание)
        sessionpourings_sql = """
        CREATE TABLE IF NOT EXISTS "sessionpourings" (
            id SERIAL PRIMARY KEY,
            session_id INTEGER NOT NULL,
            pour_number INTEGER NOT NULL DEFAULT 1,
            act VARCHAR(20),

            FOREIGN KEY (session_id) REFERENCES "sessions"(id) ON DELETE CASCADE,

            CREATE UNIQUE CONSTRAINT uq_session_pouring_number 
                UNIQUE (session_id, pour_number)
        );

        CREATE INDEX IF NOT EXISTS idx_sessionPourings_session_id ON "sessionpourings" (session_id);
        """
        sql_statements.append(sessionpourings_sql)

        # Выполнение SQL команд
        self.stdout.write("Инициализация базы данных coffeLog v6...")
        
        with connection.cursor() as cursor:
            for i, sql in enumerate(sql_statements, 1):
                self.stdout.write(f"Таблица {i}/6: {sql.strip().split(chr(10))[0]}")
                if dry_run:
                    continue
                
                cursor.execute(sql)
        
        self.stdout.write(self.style.SUCCESS('База данных инициализирована успешно!'))
