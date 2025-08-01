import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
from datetime import datetime
from config.settings import SILVER_PATH, GOLD_DAILY_SUMMARY_PATH, GOLD_CUSTOMER_SPENDING_PATH
from src.mysql_export import export_to_mysql

# MySQL connection string (edit with your credentials)
# Format: mysql+mysqlconnector://username:password@host/database
MYSQL_URL = 'mysql+mysqlconnector://root:root@localhost/financial_lakehouse'


def read_silver_data():
    """Read data from Silver layer"""
    silver_file = os.path.join(SILVER_PATH, 'transactions_silver.parquet')
    if os.path.exists(silver_file):
        df = pd.read_parquet(silver_file)
        print(f"Read {len(df)} records from Silver layer")
        return df
    else:
        print("No Silver layer data found.")
        return None


def create_daily_summary(df):
    """Create daily transaction summary"""
    print("Creating daily transaction summary...")
    
    # Convert TransactionDateTime to datetime
    df['TransactionDateTime'] = pd.to_datetime(df['TransactionDateTime'])
    df['TransactionDate'] = df['TransactionDateTime'].dt.date
    
    # Group by date and calculate metrics
    daily_summary = df.groupby('TransactionDate').agg({
        'TransactionID': 'count',
        'Amount': ['sum', 'mean', 'min', 'max'],
        'CustomerID': 'nunique',
        'TransactionType': lambda x: x.value_counts().index[0] if len(x) > 0 else 'Unknown'
    }).round(2)
    
    # Flatten column names
    daily_summary.columns = ['TransactionCount', 'TotalAmount', 'AverageAmount', 'MinAmount', 'MaxAmount', 'UniqueCustomers', 'MostCommonType']
    
    # Add date as column
    daily_summary = daily_summary.reset_index()
    
    print(f"Created daily summary for {len(daily_summary)} days")
    return daily_summary


def create_customer_spending_patterns(df):
    """Create customer spending patterns"""
    print("Creating customer spending patterns...")
    
    # Convert TransactionDateTime to datetime
    df['TransactionDateTime'] = pd.to_datetime(df['TransactionDateTime'])
    df['TransactionMonth'] = df['TransactionDateTime'].dt.to_period('M')
    
    # Group by customer, month, and transaction type
    customer_patterns = df.groupby(['CustomerID', 'CustomerName', 'Segment', 'TransactionMonth', 'TransactionType']).agg({
        'Amount': ['sum', 'count'],
        'TransactionID': 'count'
    }).round(2)
    
    # Flatten column names
    customer_patterns.columns = ['TotalSpent', 'TransactionCount', 'TransactionCount2']
    customer_patterns = customer_patterns.drop('TransactionCount2', axis=1)
    
    # Reset index
    customer_patterns = customer_patterns.reset_index()
    
    # Calculate average transaction value
    customer_patterns['AverageTransactionValue'] = (customer_patterns['TotalSpent'] / customer_patterns['TransactionCount']).round(2)
    
    # Convert TransactionMonth Period objects to strings for MySQL compatibility
    customer_patterns['TransactionMonth'] = customer_patterns['TransactionMonth'].astype(str)
    
    print(f"Created spending patterns for {len(customer_patterns)} customer-month-type combinations")
    return customer_patterns


def create_transaction_type_analysis(df):
    """Create transaction type analysis"""
    print("Creating transaction type analysis...")
    
    # Group by transaction type
    type_analysis = df.groupby('TransactionType').agg({
        'TransactionID': 'count',
        'Amount': ['sum', 'mean', 'min', 'max'],
        'CustomerID': 'nunique'
    }).round(2)
    
    # Flatten column names
    type_analysis.columns = ['TransactionCount', 'TotalAmount', 'AverageAmount', 'MinAmount', 'MaxAmount', 'UniqueCustomers']
    
    # Reset index
    type_analysis = type_analysis.reset_index()
    
    # Calculate percentage of total transactions
    total_transactions = type_analysis['TransactionCount'].sum()
    type_analysis['PercentageOfTotal'] = (type_analysis['TransactionCount'] / total_transactions * 100).round(2)
    
    print(f"Created transaction type analysis for {len(type_analysis)} transaction types")
    return type_analysis


def create_customer_segment_analysis(df):
    """Create customer segment analysis"""
    print("Creating customer segment analysis...")
    
    # Group by customer segment
    segment_analysis = df.groupby('Segment').agg({
        'TransactionID': 'count',
        'Amount': ['sum', 'mean', 'min', 'max'],
        'CustomerID': 'nunique'
    }).round(2)
    
    # Flatten column names
    segment_analysis.columns = ['TransactionCount', 'TotalAmount', 'AverageAmount', 'MinAmount', 'MaxAmount', 'UniqueCustomers']
    
    # Reset index
    segment_analysis = segment_analysis.reset_index()
    
    # Calculate average transactions per customer
    segment_analysis['AvgTransactionsPerCustomer'] = (segment_analysis['TransactionCount'] / segment_analysis['UniqueCustomers']).round(2)
    
    print(f"Created segment analysis for {len(segment_analysis)} customer segments")
    return segment_analysis


def save_to_gold(df, path, table_name):
    """Save DataFrame to Gold layer"""
    if not os.path.exists(os.path.dirname(path)):
        os.makedirs(os.path.dirname(path))
    
    # Add Gold layer metadata
    df['_gold_processed_timestamp'] = datetime.now()
    df['_table_name'] = table_name
    
    # Save as Parquet
    df.to_parquet(path, index=False)
    print(f"Saved {len(df)} records to Gold layer at {path}")


def main():
    """Main Gold layer aggregation process"""
    print("Starting Gold layer processing...")
    
    # Read from Silver layer
    silver_df = read_silver_data()
    if silver_df is None:
        print("No data to process in Gold layer.")
        return
    
    # Create daily summary
    daily_summary = create_daily_summary(silver_df)
    daily_summary_path = os.path.join(GOLD_DAILY_SUMMARY_PATH, 'daily_summary.parquet')
    save_to_gold(daily_summary, daily_summary_path, 'daily_summary')
    export_to_mysql(daily_summary, 'daily_summary', MYSQL_URL, if_exists='replace')
    
    # Create customer spending patterns
    customer_patterns = create_customer_spending_patterns(silver_df)
    customer_patterns_path = os.path.join(GOLD_CUSTOMER_SPENDING_PATH, 'customer_spending_patterns.parquet')
    save_to_gold(customer_patterns, customer_patterns_path, 'customer_spending_patterns')
    export_to_mysql(customer_patterns, 'customer_spending_patterns', MYSQL_URL, if_exists='replace')
    
    # Create transaction type analysis
    type_analysis = create_transaction_type_analysis(silver_df)
    save_to_gold(type_analysis, os.path.join(GOLD_DAILY_SUMMARY_PATH, 'transaction_type_analysis.parquet'), 'transaction_type_analysis')
    
    # Create customer segment analysis
    segment_analysis = create_customer_segment_analysis(silver_df)
    save_to_gold(segment_analysis, os.path.join(GOLD_CUSTOMER_SPENDING_PATH, 'customer_segment_analysis.parquet'), 'customer_segment_analysis')
    
    print("Gold layer processing completed successfully!")
    print(f"Created {len(daily_summary)} daily summaries")
    print(f"Created {len(customer_patterns)} customer spending patterns")
    print(f"Created {len(type_analysis)} transaction type analyses")
    print(f"Created {len(segment_analysis)} customer segment analyses")


if __name__ == "__main__":
    main() 