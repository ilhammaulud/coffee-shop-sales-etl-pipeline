import pandas as pd

def transform_data(df):
    df = df.copy()

    # data cleaning

    # data transformation

    df['revenue'] = df['transaction_qty'] * df['unit_price']

    # data modeling

    dim_product = df[[
    'product_id',
    'product_category',
    'product_type',
    'product_detail'
    ]].drop_duplicates().reset_index(drop=True)

    dim_store = df[[
    'store_id',
    'store_location'
    ]].drop_duplicates().reset_index(drop=True)

    fact_sales = df[[
    'transaction_id',
    'product_id',
    'store_id',
    'transaction_date',
    'transaction_time',
    'transaction_qty',
    'unit_price',
    'revenue'
    ]].copy()

    # Data validation

    if not dim_product['product_id'].is_unique:
        raise ValueError("Duplicate product ID detected")

    if not dim_store['store_id'].is_unique:
        raise ValueError("Duplicate store ID detected")

    if not fact_sales['transaction_id'].is_unique:
        raise ValueError("Duplicate transaction ID detected")

    if fact_sales.isna().any().any():
        raise ValueError("Missing value detected in fact_sales")

    return dim_product, dim_store, fact_sales