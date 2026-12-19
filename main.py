import logging
import time
from pathlib import Path
from extract import extract_data
from transform import transform_data
from load import load_data

BASE_DIR = Path(__file__).resolve().parent
file_path = BASE_DIR / "data" / "raw" / "Coffee Shop Sales.xlsx"

log_dir = BASE_DIR / "logs"
log_dir.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(log_dir / "etl.log"),
        logging.StreamHandler()
    ]
)

start_time = time.perf_counter()

try:
    logging.info("Starting extraction...")
    df = extract_data(file_path)
    logging.info(f"Extraction completed: {len(df)} rows")

    logging.info("Starting transformation...")
    dim_product, dim_store, fact_sales = transform_data(df)
    logging.info("Transformation completed")

    logging.info("Starting load to PostgreSQL...")
    load_data(dim_product, dim_store, fact_sales)

    logging.info("ETL Pipeline Completed")

except Exception as e:
    logging.exception(f"ETL Pipeline Failed: {e}")
    raise

finally:
    end_time = time.perf_counter()
    duration = end_time - start_time

    logging.info(f"Execution Time: {duration:.2f} seconds")