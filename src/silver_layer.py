import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from datetime import datetime
from config.settings import BRONZE_PATH, SILVER_PATH, CUSTOMER_DEMOGRAPHICS_PATH


def read_bronze_data():
    """Read data from Bronze layer"""
    bronze_file = os.path.join(BRONZE_PATH, 'transactions_bronze.parquet')
    if os.path.exists(bronze_file):
        df = pd.read_parquet(bronze_file)
        print(f"Read {len(df)} records from Bronze layer")
        return df
    else:
        print("No Bronze layer data found.")
        return None


def read_customer_demographics():
    """Read customer demographics data"""
    if os.path.exists(CUSTOMER_DEMOGRAPHICS_PATH):
        df = pd.read_csv(CUSTOMER_DEMOGRAPHICS_PATH)
        print(f"Read {len(df)} customer records")
        return df
    else:
        print("No customer demographics data found.")
        return None


def apply_data_quality_checks(df):
    """Apply data quality checks and cleansing"""
    print("Applying data quality checks...")
    
    # Remove duplicates
    initial_count = len(df)
    df = df.drop_duplicates(subset=['TransactionID'])
    print(f"Removed {initial_count - len(df)} duplicate records")
    
    # Handle missing values
    df['Amount'] = df['Amount'].fillna(0.0)
    df['Currency'] = df['Currency'].fillna('USD')
    df['Status'] = df['Status'].fillna('Unknown')
    
    # Standardize text fields
    df['TransactionType'] = df['TransactionType'].str.upper()
    df['Currency'] = df['Currency'].str.upper()
    df['Status'] = df['Status'].str.title()
    
    # Validate Status values
    valid_statuses = ['Completed', 'Pending', 'Failed']
    df['Status'] = df['Status'].apply(lambda x: x if x in valid_statuses else 'Unknown')
    
    # Validate Amount (should be positive)
    df['Amount'] = df['Amount'].abs()
    
    # Standardize Currency names
    currency_mapping = {
        'USD': 'US Dollar',
        'EUR': 'Euro',
        'GBP': 'British Pound',
        'INR': 'Indian Rupee'
    }
    df['Currency'] = df['Currency'].map(currency_mapping).fillna(df['Currency'])
    
    print(f"Data quality checks completed. {len(df)} records remaining.")
    return df


def enrich_with_customer_data(transactions_df, customers_df):
    """Enrich transactions with customer demographics"""
    if customers_df is not None:
        print("Enriching with customer data...")
        enriched_df = transactions_df.merge(
            customers_df[['CustomerID', 'CustomerName', 'Segment']], 
            on='CustomerID', 
            how='left'
        )
        print(f"Enriched {len(enriched_df)} records with customer data")
        return enriched_df
    else:
        print("No customer data available for enrichment.")
        return transactions_df


def save_to_silver(df, path):
    """Save DataFrame to Silver layer"""
    if not os.path.exists(os.path.dirname(path)):
        os.makedirs(os.path.dirname(path))
    
    # Add Silver layer metadata
    df['_silver_processed_timestamp'] = datetime.now()
    df['_data_quality_score'] = 1.0  # Simplified quality score
    
    # Save as Parquet
    df.to_parquet(path, index=False)
    print(f"Saved {len(df)} records to Silver layer at {path}")


def main():
    """Main Silver layer transformation process"""
    print("Starting Silver layer processing...")
    
    # Read from Bronze layer
    bronze_df = read_bronze_data()
    if bronze_df is None:
        print("No data to process in Silver layer.")
        return
    
    # Read customer demographics
    customers_df = read_customer_demographics()
    
    # Apply data quality checks and cleansing
    cleaned_df = apply_data_quality_checks(bronze_df)
    
    # Enrich with customer data
    enriched_df = enrich_with_customer_data(cleaned_df, customers_df)
    
    # Save to Silver layer
    silver_file = os.path.join(SILVER_PATH, 'transactions_silver.parquet')
    save_to_silver(enriched_df, silver_file)
    
    print("Silver layer processing completed successfully!")


if __name__ == "__main__":
    main() 