-- AIDAR Database Schema
-- PostgreSQL schema for incident reporting system

-- Drop tables if they exist (for fresh setup)
DROP TABLE IF EXISTS incident_clusters CASCADE;
DROP TABLE IF EXISTS incidents CASCADE;

-- Create incidents table
CREATE TABLE incidents (
    id SERIAL PRIMARY KEY,
    description TEXT NOT NULL,
    category VARCHAR(50) NOT NULL DEFAULT 'Other',
    severity VARCHAR(20) NOT NULL DEFAULT 'Medium',
    summary TEXT,
    latitude FLOAT NOT NULL,
    longitude FLOAT NOT NULL,
    image_url VARCHAR(255),
    phone VARCHAR(20),
    status VARCHAR(20) NOT NULL DEFAULT 'Pending',
    cluster_id INTEGER,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create incident_clusters table
CREATE TABLE incident_clusters (
    id SERIAL PRIMARY KEY,
    center_lat FLOAT NOT NULL,
    center_lon FLOAT NOT NULL,
    incident_count INTEGER DEFAULT 0,
    severity VARCHAR(20) NOT NULL,
    summary TEXT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes for better query performance
CREATE INDEX idx_incidents_status ON incidents(status);
CREATE INDEX idx_incidents_category ON incidents(category);
CREATE INDEX idx_incidents_severity ON incidents(severity);
CREATE INDEX idx_incidents_timestamp ON incidents(timestamp DESC);
CREATE INDEX idx_incidents_location ON incidents(latitude, longitude);
CREATE INDEX idx_incidents_cluster ON incidents(cluster_id);

-- Create trigger to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_incidents_updated_at 
    BEFORE UPDATE ON incidents 
    FOR EACH ROW 
    EXECUTE FUNCTION update_updated_at_column();

-- Insert sample data (optional)
INSERT INTO incidents (description, category, severity, summary, latitude, longitude, status) VALUES
('Major fire at downtown building! Multiple floors engulfed in flames.', 'Fire', 'High', 'Major fire at downtown building with multiple floors affected.', 40.7580, -73.9855, 'Pending'),
('Severe flooding on Main Street. Water level rising rapidly.', 'Flood', 'High', 'Severe flooding on Main Street with rising water levels.', 40.7614, -73.9776, 'Pending'),
('Car accident at 5th Avenue. Two vehicles involved.', 'Accident', 'Medium', 'Car accident at 5th Avenue with minor injuries.', 40.7549, -73.9840, 'Pending'),
('Person injured at subway station. Need medical assistance.', 'Medical', 'High', 'Injury at subway station requiring urgent medical attention.', 40.7614, -73.9776, 'In Progress'),
('Building partially collapsed on West Side.', 'Collapse', 'High', 'Building collapse on West Side with potential trapped victims.', 40.7489, -73.9680, 'Pending');

-- Display table information
SELECT 'Database schema created successfully!' AS message;
SELECT COUNT(*) AS incident_count FROM incidents;
