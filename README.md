
# Coffee Shop Sales — End-to-End ETL Pipeline

## Project Overview

This project implements an end-to-end ETL pipeline using
Python and PostgreSQL to process 149,116 coffee shop
sales records into structured, analytics-ready data.

The pipeline transforms raw Excel data into a dimensional
data model and provides a SQL data mart to support
business reporting and analysis.

## Project Objectives

- Extract transactional data from an Excel file.
- Perform data transformation and quality validation.
- Implement dimensional modeling using a star schema.
- Load structured data into PostgreSQL.
- Create a sales data mart using SQL views.
- Implement reusable ETL modules, error handling,
  logging, and execution time monitoring.

## Tech Stack

- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- SQL
- Python-dotenv
- Git

## Dataset

Source: [Coffee Shop Sales - Kaggle](https://www.kaggle.com/datasets/ahmedabbas757/coffee-sales)

Total records: 149,116

## Pipeline Architecture

Raw Excel Data
    |
    v
Extract (Python)
    |
    v
Transform & Data Validation (Pandas)
    |
    v
Load (SQLAlchemy)
    |
    v
PostgreSQL Data Warehouse
    |
    v
SQL Data Mart

## Data Modeling

The data warehouse uses a simple star schema
consisting of one fact table and two dimension tables.

| Table | Description |
|---|---|
| dim_product | Product information |
| dim_store | Store information |
| fact_sales | Transaction-level sales data |

Primary keys and foreign keys are implemented to
maintain relational data integrity.

## Data Quality

- Primary key uniqueness validation
- Missing value detection
- Empty DataFrame validation
- Revenue calculation
- Referential integrity enforced by PostgreSQL

## Loading Strategy

The pipeline uses a full-refresh loading strategy.

Existing records are replaced within a database
transaction before loading the complete transformed dataset.

This approach prevents duplicate records during repeated
execution with the same source data.

If loading fails, the database transaction is rolled back.

## Monitoring

The pipeline includes:

- Execution timestamps
- Error handling
- File and terminal logging
- Total execution time monitoring

## How to Run

1. Clone this repository.
2. Download the dataset from Kaggle.
3. Place Coffee Shop Sales.xlsx inside data/raw/.
4. Install the required Python libraries:

   python -m pip install -r requirements.txt

5. Create a PostgreSQL database named coffee_shop_dw.
6. Copy .env.example to .env and update the credentials.
7. Execute sql/schema.sql in the target database.
8. Run the ETL pipeline:

   python main.py

9. Execute sql/data_mart.sql to create the analytical view.

## Output

- Product dimension table
- Store dimension table
- Sales fact table
- Daily sales data mart
- ETL execution logs

## Future Improvements

- Incremental loading
- Workflow orchestration using Apache Airflow
- Docker containerization
- Automated data quality testing

## Author

Ilham Maulud
