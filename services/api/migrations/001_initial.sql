-- Initial MVP schema for Mawsim
create table if not exists venues (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists zones (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists portals (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists barriers (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists populations (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists scenarios (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists simulation_runs (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists metrics (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists heat_profiles (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists incident_events (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
