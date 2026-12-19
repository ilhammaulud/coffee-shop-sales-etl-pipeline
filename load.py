import os
from sqlalchemy import create_engine, URL, text
from dotenv import load_dotenv

load_dotenv()

def load_data(dim_product, dim_store, fact_sales):

    url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME")
    )

    engine = create_engine(url)

    if any(table.empty for table in (
        dim_product, dim_store, fact_sales
    )):
        raise ValueError("Empty DataFrame detected")

    with engine.begin() as conn:

        conn.execute(text("""
            TRUNCATE TABLE fact_sales, dim_product, dim_store;
        """))

        dim_product.to_sql(
            'dim_product',
            con=conn,
            if_exists='append',
            index=False
        )

        dim_store.to_sql(
            'dim_store',
            con=conn,
            if_exists='append',
            index=False
        )

        fact_sales.to_sql(
            'fact_sales',
            con=conn,
            if_exists='append',
            index=False
        )

    print("Data successfully loaded")