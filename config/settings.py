import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')

LANDING_ZONE_PATH = os.path.join(DATA_DIR, 'landing_zone')
BRONZE_PATH = os.path.join(DATA_DIR, 'bronze', 'transactions_bronze')
SILVER_PATH = os.path.join(DATA_DIR, 'silver', 'transactions_silver')
GOLD_DAILY_SUMMARY_PATH = os.path.join(DATA_DIR, 'gold', 'daily_transaction_summary_delta')
GOLD_CUSTOMER_SPENDING_PATH = os.path.join(DATA_DIR, 'gold', 'customer_spending_patterns_delta')
CUSTOMER_DEMOGRAPHICS_PATH = os.path.join(DATA_DIR, 'landing_zone', 'customer_demographics.csv') 