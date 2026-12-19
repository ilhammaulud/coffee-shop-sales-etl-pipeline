CREATE OR REPLACE VIEW mart_daily_sales AS
SELECT
    fs.transaction_date,
    ds.store_location,
    dp.product_category,
    SUM(fs.transaction_qty) AS total_qty,
    SUM(fs.revenue) AS total_revenue
FROM fact_sales AS fs
JOIN dim_store AS ds
    ON fs.store_id = ds.store_id
JOIN dim_product AS dp
    ON fs.product_id = dp.product_id
GROUP BY
    fs.transaction_date,
    ds.store_location,
    dp.product_category;