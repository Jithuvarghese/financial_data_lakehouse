import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta
from config.settings import LANDING_ZONE_PATH, CUSTOMER_DEMOGRAPHICS_PATH

fake = Faker()

TRANSACTION_TYPES = ["Purchase", "Withdrawal", "Deposit", "Transfer"]
CURRENCIES = ["USD", "EUR", "GBP", "INR"]
STATUSES = ["Completed", "Pending", "Failed"]

NUM_CUSTOMERS = 100
NUM_INITIAL_TRANSACTIONS = 500
NUM_INCREMENTAL_TRANSACTIONS = 100

CUSTOMER_DEMOGRAPHICS_FILE = CUSTOMER_DEMOGRAPHICS_PATH


def generate_customer_demographics():
    customers = []
    for i in range(1, NUM_CUSTOMERS + 1):
        customers.append({
            "CustomerID": i,
            "CustomerName": fake.name(),
            "Segment": random.choice(["Retail", "Corporate", "SMB"])
        })
    df = pd.DataFrame(customers)
    df.to_csv(CUSTOMER_DEMOGRAPHICS_FILE, index=False)
    return df

def generate_transactions(customers, num_records, start_id=1, start_time=None):
    transactions = []
    now = datetime.now() if start_time is None else start_time
    for i in range(start_id, start_id + num_records):
        customer = customers.sample(1).iloc[0]
        transactions.append({
            "TransactionID": i,
            "TransactionDateTime": (now - timedelta(minutes=random.randint(0, 1440))).strftime("%Y-%m-%d %H:%M:%S"),
            "CustomerID": customer["CustomerID"],
            "AccountID": random.randint(10000, 99999),
            "TransactionType": random.choice(TRANSACTION_TYPES),
            "Amount": round(random.uniform(10, 1000), 2),
            "Currency": random.choice(CURRENCIES),
            "MerchantName": fake.company(),
            "Location": fake.city(),
            "Status": random.choice(STATUSES)
        })
    return pd.DataFrame(transactions)

def save_transactions(df, filename):
    file_path = os.path.join(LANDING_ZONE_PATH, filename)
    df.to_csv(file_path, index=False)
    return file_path

def generate_initial_data():
    if not os.path.exists(LANDING_ZONE_PATH):
        os.makedirs(LANDING_ZONE_PATH)
    customers = generate_customer_demographics()
    transactions = generate_transactions(customers, NUM_INITIAL_TRANSACTIONS, start_id=1)
    save_transactions(transactions, "initial_transactions.csv")
    print("Initial data generated.")

def generate_incremental_data():
    customers = pd.read_csv(CUSTOMER_DEMOGRAPHICS_FILE)
    # Simulate new transactions
    last_id = NUM_INITIAL_TRANSACTIONS
    now = datetime.now()
    new_transactions = generate_transactions(customers, NUM_INCREMENTAL_TRANSACTIONS, start_id=last_id+1, start_time=now)
    # Simulate updates to existing transactions
    initial_file = os.path.join(LANDING_ZONE_PATH, "initial_transactions.csv")
    if os.path.exists(initial_file):
        initial_df = pd.read_csv(initial_file)
        update_sample = initial_df.sample(min(10, len(initial_df)))
        update_sample["Status"] = update_sample["Status"].apply(lambda x: "Completed" if x != "Completed" else "Failed")
        update_sample["TransactionDateTime"] = now.strftime("%Y-%m-%d %H:%M:%S")
        updates_file = f"incremental_updates_{now.strftime('%Y%m%d_%H%M%S')}.csv"
        save_transactions(update_sample, updates_file)
    # Save new transactions
    new_file = f"incremental_transactions_{now.strftime('%Y%m%d_%H%M%S')}.csv"
    save_transactions(new_transactions, new_file)
    print("Incremental data generated.")

if __name__ == "__main__":
    generate_initial_data()
    generate_incremental_data() 