CREATE TABLE IF NOT EXISTS api_requests (
    id SERIAL PRIMARY KEY,
    method VARCHAR(10),
    uri VARCHAR(255),
    ip_address VARCHAR(50),
    body_size INTEGER,
    response_status INTEGER,
    duration_ms BIGINT,
    anomaly_score FLOAT,
    is_anomaly BOOLEAN,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
