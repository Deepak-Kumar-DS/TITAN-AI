CREATE TABLE transactions (transaction_id VARCHAR(20) PRIMARY KEY, timestamp TIMESTAMP NOT NULL, customer_id VARCHAR(20) NOT NULL, merchant_category VARCHAR(40), amount DECIMAL(14,2) NOT NULL, currency CHAR(3), country CHAR(2), channel VARCHAR(30), device_age_days INTEGER, account_age_days INTEGER, transactions_24h INTEGER, distance_from_home_km DECIMAL(10,2), failed_logins_24h INTEGER, is_international BOOLEAN, label_fraud BOOLEAN);
CREATE INDEX idx_tx_timestamp ON transactions(timestamp);
CREATE INDEX idx_tx_customer ON transactions(customer_id);
