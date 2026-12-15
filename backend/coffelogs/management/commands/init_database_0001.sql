-- CoffeLog v6 Migration 0001: Initial Database Schema
-- Generated: 2026-12-15

BEGIN;

-- =========================================================================
-- 1. POURINGS (вливания)
-- =========================================================================
CREATE TABLE "pourings" (
    "id" SERIAL PRIMARY KEY,
    "datetime" TIMESTAMP NOT NULL UNIQUE,
    "pour_number" INTEGER NOT NULL,
    "is_bloom" BOOLEAN NOT NULL DEFAULT FALSE,
    "pour_weight" DECIMAL(10,2) NOT NULL,
    "start_time" TIMESTAMP NOT NULL,
    "end_time" TIMESTAMP NOT NULL,
    "created_at" TIMESTAMP NOT NULL DEFAULT NOW()
);

-- =========================================================================
-- 2. COFFEEPACKS (пачки кофе)
-- =========================================================================
CREATE TABLE "coffeepacks" (
    "id" SERIAL PRIMARY KEY,
    "name" VARCHAR(100) NOT NULL,
    "roast_date" DATE NOT NULL,
    "opening_date" DATE NOT NULL,
    "descriptors" JSONB DEFAULT '[]'::JSONB[],
    "vendor" VARCHAR(100),
    "processing_method" VARCHAR(50),
    "act" VARCHAR(20),
    "comment" TEXT,
    "created_at" TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_coffeePacks_opening_date ON "coffeepacks" ("opening_date" DESC);
CREATE INDEX idx_coffeePacks_processing_method ON "coffeepacks" ("processing_method");

-- =========================================================================
-- 3. WATERBATCHES (вода)
-- =========================================================================
CREATE TABLE "waterbatches" (
    "id" SERIAL PRIMARY KEY,
    "name" VARCHAR(100) NOT NULL,
    "date" DATE NOT NULL,
    "ppm" INTEGER NOT NULL,
    "act" VARCHAR(20),
    "created_at" TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_waterBatches_date ON "waterbatches" ("date" DESC);

-- =========================================================================
-- 4. GRINDERS (кофемолки)
-- =========================================================================
CREATE TABLE "grinders" (
    "id" SERIAL PRIMARY KEY,
    "name" VARCHAR(100) NOT NULL,
    "date" DATE NOT NULL,
    "act" VARCHAR(20),
    "comment" TEXT,
    "created_at" TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_grinders_date ON "grinders" ("date" DESC);

-- =========================================================================
-- 5. SESSIONS (сессии приготовления)
-- =========================================================================
CREATE TABLE "sessions" (
    "id" SERIAL PRIMARY KEY,
    "datetime" TIMESTAMP NOT NULL UNIQUE,
    "coffee_pack_id" INTEGER NOT NULL,
    "water_batch_id" INTEGER NOT NULL,
    "pour_number" INTEGER NOT NULL DEFAULT 1,
    "coffee_weight" DECIMAL(10,2) NOT NULL,
    "water_weight" DECIMAL(10,2) NOT NULL,
    "grind_size" VARCHAR(50),
    "grinder_id" INTEGER,
    "temperature_celsius" DECIMAL(5,1) NOT NULL,
    "total_time_minutes" INTEGER NOT NULL,
    "acidity" INTEGER NOT NULL DEFAULT 0,
    "sweetness" INTEGER NOT NULL DEFAULT 0,
    "bitterness" INTEGER NOT NULL DEFAULT 0,
    "descriptors" JSONB DEFAULT '[]'::JSONB[],
    "comment" TEXT,
    "created_at" TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_sessions_datetime ON "sessions" ("datetime" DESC);
CREATE INDEX idx_sessions_coffee_pack_id ON "sessions" ("coffee_pack_id");
CREATE INDEX idx_sessions_water_batch_id ON "sessions" ("water_batch_id");
CREATE INDEX idx_sessions_grinder_id ON "sessions" ("grinder_id");

-- =========================================================================
-- 6. SESSIONPOURINGS (связь сессия-вливание)
-- =========================================================================
CREATE TABLE "sessionpourings" (
    "id" SERIAL PRIMARY KEY,
    "session_id" INTEGER NOT NULL,
    "pour_number" INTEGER NOT NULL DEFAULT 1,
    "act" VARCHAR(20),

    FOREIGN KEY ("session_id") REFERENCES "sessions"("id") ON DELETE CASCADE,

    CONSTRAINT uq_session_pouring_number UNIQUE ("session_id", "pour_number")
);

CREATE INDEX idx_sessionPourings_session_id ON "sessionpourings" ("session_id");

COMMIT;
