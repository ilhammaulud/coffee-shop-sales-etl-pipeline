CREATE TABLE IF NOT EXISTS dim_product (
    product_id INTEGER PRIMARY KEY,
    product_category VARCHAR(100),
    product_type VARCHAR(100),
    product_detail VARCHAR(255)
);

CREATE TABLE IF NOT EXISTS dim_store (
    store_id INTEGER PRIMARY KEY,
    store_location VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS fact_sales (
    transaction_id INTEGER PRIMARY KEY,
    product_id INTEGER REFERENCES dim_product(product_id),
    store_id INTEGER REFERENCES dim_store(store_id),
    transaction_date DATE,
    transaction_time TIME,
    transaction_qty INTEGER,
    unit_price NUMERIC(12,2),
    revenue NUMERIC(12,2)
);