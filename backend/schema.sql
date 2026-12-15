-- CoffeLog v6 Database Schema
-- PostgreSQL-compatible schema for the coffee diary application
-- Generated: 2026-12-15

-- =========================================================================
-- 1. POURINGS (вливания)
-- =========================================================================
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

-- =========================================================================
-- 2. COFFEEPACKS (пачки кофе)
-- =========================================================================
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

-- Индексы для coffeePacks
CREATE INDEX IF NOT EXISTS idx_coffeePacks_opening_date ON "coffeepacks" (opening_date DESC);
CREATE INDEX IF NOT EXISTS idx_coffeePacks_processing_method ON "coffeepacks" (processing_method);

-- =========================================================================
-- 3. WATERBATCHES (вода)
-- =========================================================================
CREATE TABLE IF NOT EXISTS "waterbatches" (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    date DATE NOT NULL,
    ppm INTEGER NOT NULL,
    act VARCHAR(20),
    created_at TIMESTAMP DEFAULT NOW()
);

-- Индексы для waterBatches
CREATE INDEX IF NOT EXISTS idx_waterBatches_date ON "waterbatches" (date DESC);

-- =========================================================================
-- 4. GRINDERS (кофемолки)
-- =========================================================================
CREATE TABLE IF NOT EXISTS "grinders" (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    date DATE NOT NULL,
    act VARCHAR(20),
    comment TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Индексы для grinders
CREATE INDEX IF NOT EXISTS idx_grinders_date ON "grinders" (date DESC);

-- =========================================================================
-- 5. SESSIONS (сессии приготовления)
-- =========================================================================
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

-- Индексы для sessions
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

-- =========================================================================
-- 6. SESSIONPOURINGS (связь сессия-вливание)
-- =========================================================================
CREATE TABLE IF NOT EXISTS "sessionpourings" (
    id SERIAL PRIMARY KEY,
    session_id INTEGER NOT NULL,
    pour_number INTEGER NOT NULL DEFAULT 1,
    act VARCHAR(20),

    FOREIGN KEY (session_id) REFERENCES "sessions"(id) ON DELETE CASCADE,

    CREATE UNIQUE CONSTRAINT uq_session_pouring_number 
        UNIQUE (session_id, pour_number)
);

-- Индексы для sessionPourings
CREATE INDEX IF NOT EXISTS idx_sessionPourings_session_id ON "sessionpourings" (session_id);

-- =========================================================================
-- Примеры данных (для тестирования)
-- =========================================================================
INSERT INTO "coffeepacks" ("name", "roast_date", "opening_date", "vendor", "processing_method", "act") VALUES
    ('Ethiopia Yirgacheffe', '2026-10-15', '2026-10-15', 'Specialty Roasters', 'Washed', 'F'),
    ('Brazil Santos', '2026-09-20', '2026-09-20', 'Amazon Coffee Co.', 'Natural', 'M');

INSERT INTO "waterbatches" ("name", "date", "ppm", "act") VALUES
    ('Сухая вода', '2026-12-15', 50, 'G'),
    ('Фильтрованная вода', '2026-12-14', 85, 'M');

INSERT INTO "grinders" ("name", "date", "act") VALUES
    ('Baratza Encore', '2026-11-01', 'F');

-- =========================================================================
-- Витраинные функции и views для удобства
-- =========================================================================
-- Список всех вливаний с именем пачки кофе
CREATE VIEW v_pourings_with_coffee_pack AS
SELECT 
    p.id,
    p.datetime,
    p.pour_number,
    p.is_bloom,
    p.pour_weight,
    p.start_time,
    p.end_time,
    cp.name as coffee_name,
    cp.roast_date,
    cp.vendor,
    cp.processing_method
FROM "pourings" p
LEFT JOIN "coffeepacks" cp ON (
    SELECT id FROM "sessions" s WHERE s.pour_number = p.pour_number LIMIT 1
);

-- Список всех сессий с суммарными данными
CREATE VIEW v_session_summary AS
SELECT 
    s.id,
    s.datetime,
    s.coffee_pack_id,
    s.water_batch_id,
    s.pour_number,
    s.coffee_weight,
    s.water_weight,
    s.grind_size,
    s.temperature_celsius,
    s.total_time_minutes,
    COALESCE(SUM(sp.pour_weight), 0) as total_pouring_weight,
    ROUND(AVG(s.acidity), 1) as avg_acidity,
    ROUND(AVG(s.sweetness), 1) as avg_sweetness,
    ROUND(AVG(s.bitterness), 1) as avg_bitterness
FROM "sessions" s
LEFT JOIN "sessionpourings" sp ON s.id = sp.session_id
GROUP BY s.id;
