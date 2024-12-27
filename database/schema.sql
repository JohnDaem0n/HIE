-- Table to store portfolio data
CREATE TABLE portfolios (
    id SERIAL PRIMARY KEY,
    user_id UUID NOT NULL,
    name VARCHAR(255) NOT NULL,
    balance NUMERIC(18, 8) DEFAULT 0
);

-- Table to store trade logs
CREATE TABLE trade_logs (
    id SERIAL PRIMARY KEY,
    portfolio_id INT NOT NULL REFERENCES portfolios(id),
    trade_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    pair VARCHAR(50) NOT NULL,
    side VARCHAR(10) NOT NULL,
    amount NUMERIC(18, 8),
    price NUMERIC(18, 8)
);

-- Table to store sentiment analysis data
CREATE TABLE sentiment_analysis (
    id SERIAL PRIMARY KEY,
    platform VARCHAR(50) NOT NULL,
    query VARCHAR(255) NOT NULL,
    sentiment_score NUMERIC(5, 2),
    analysis_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
