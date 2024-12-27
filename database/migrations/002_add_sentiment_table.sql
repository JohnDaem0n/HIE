CREATE TABLE sentiment_analysis (
    id SERIAL PRIMARY KEY,
    asset VARCHAR(50) NOT NULL,
    sentiment_score NUMERIC(5, 2) NOT NULL,
    source VARCHAR(50) NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
