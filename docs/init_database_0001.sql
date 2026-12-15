-- CoffeLog Database Schema - Init v2 (v6.0)
-- All UUID, ACT as boolean (not NULL: 0 or 1), time fields HH:MM format
-- Version: 2.0
-- Created: 2026-12-15

-- Drop existing tables if they exist (cascade order to respect FK constraints)
DROP TABLE IF EXISTS session_pourings CASCADE;
DROP TABLE IF EXISTS sessions CASCADE;
DROP TABLE IF EXISTS grinders CASCADE;
DROP TABLE IF EXISTS water_batches CASCADE;
DROP TABLE IF EXISTS coffee_packs CASCADE;
DROP TABLE IF EXISTS pourings CASCADE;

-- Table: Pourings (вливания)
CREATE TABLE pourings (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    datetime TIMESTAMP WITH TIME ZONE NOT NULL,
    pour_number INTEGER NOT NULL UNIQUE,
    is_bloom BOOLEAN DEFAULT FALSE,
    pour_weight DECIMAL(10,3) NOT NULL,
    start_time TIME NOT NULL,  -- HH:MM format
    end_time TIME
);

-- Table: CoffeePacks (пачки кофе)
CREATE TABLE coffee_packs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    roast_date DATE NOT NULL,
    opening_date DATE NOT NULL,
    descriptors TEXT,
    vendor VARCHAR(100),
    processing_method VARCHAR(100),
    act BOOLEAN NOT NULL DEFAULT FALSE,  -- Actuality: true/false (not activity!)
    comment TEXT
);

-- Table: WaterBatches (вода)
CREATE TABLE water_batches (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    date DATE NOT NULL,
    ppm DECIMAL(10,3),
    act BOOLEAN NOT NULL DEFAULT FALSE  -- Actuality: true/false
);

-- Table: Grinders (кофемолки)
CREATE TABLE grinders (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    date DATE NOT NULL,
    act BOOLEAN NOT NULL DEFAULT FALSE  -- Actuality: true/false
);

-- Table: Sessions (сессии приготовления)
CREATE TABLE sessions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    datetime TIMESTAMP WITH TIME ZONE NOT NULL,
    coffee_pack_id UUID REFERENCES coffee_packs(id),
    water_batch_id UUID REFERENCES water_batches(id),
    pour_number INTEGER NOT NULL,
    coffee_weight DECIMAL(10,3) NOT NULL,
    water_weight DECIMAL(10,3) NOT NULL,
    grind_size VARCHAR(50),
    grinder_id UUID REFERENCES grinders(id),
    temperature_celsius DECIMAL(5,2),
    total_time_minutes INTEGER,
    acidity VARCHAR(50),
    sweetness VARCHAR(50),
    bitterness VARCHAR(50),
    descriptors TEXT,
    comment TEXT
);

-- Table: SessionPourings (связь сессия-вливание - без pour_number в FK)
CREATE TABLE session_pourings (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    session_id UUID REFERENCES sessions(id) ON DELETE CASCADE,
    pouring_id UUID REFERENCES pourings(id) ON DELETE CASCADE
);

-- Create indexes for performance
CREATE INDEX idx_sessions_datetime ON sessions(datetime DESC);
CREATE INDEX idx_sessions_coffee_pack ON sessions(coffee_pack_id);
CREATE INDEX idx_sessions_water_batch ON sessions(water_batch_id);
CREATE INDEX idx_sessions_grinder ON sessions(grinder_id);
CREATE INDEX idx_pourings_datetime ON pourings(datetime DESC);
CREATE INDEX idx_pourings_pour_number ON pourings(pour_number);
CREATE INDEX idx_water_batches_date ON water_batches(date);
CREATE INDEX idx_grinders_date ON grinders(date);

-- View: Pouring Details with Session Info
CREATE VIEW v_pouring_details AS
SELECT 
    p.id,
    p.datetime,
    p.pour_number,
    p.is_bloom,
    p.pour_weight,
    p.start_time,
    p.end_time,
    s.id AS session_id,
    s.coffee_pack_name,
    s.water_batch_name,
    s.grinder_name,
    s.temperature_celsius,
    s.acidity,
    s.sweetness,
    s.bitterness
FROM pourings p
LEFT JOIN sessions s ON TRUE  -- Join by pouring_number match instead of session_pourings table
WHERE EXISTS (
    SELECT 1 FROM pourings p2 
    WHERE p2.id = p.id AND p2.pour_number = s.pour_number
);
