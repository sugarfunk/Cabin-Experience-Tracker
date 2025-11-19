-- Initialize PostGIS extension
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS postgis_topology;

-- Create full text search configuration for English
CREATE TEXT SEARCH CONFIGURATION IF NOT EXISTS english_cabin (COPY = pg_catalog.english);

-- Grant permissions
GRANT ALL PRIVILEGES ON DATABASE cabin_tracker TO cabin_user;
