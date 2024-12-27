-- Migration --1: Create initial tables
BEGIN;

-- Apply schema changes from schema.sql
\i schema.sql

COMMIT;