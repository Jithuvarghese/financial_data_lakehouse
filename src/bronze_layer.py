import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pandas as pd
import shutil
from datetime import datetime
from config.settings import LANDING_ZONE_PATH, BRONZE_PATH

ARCHIVE_PATH = os.path.join(LANDING_ZONE_PATH, 'archive')


def get_new_files():
    """Get all CSV files in landing zone except customer_demographics.csv"""
    files = [f for f in os.listdir(LANDING_ZONE_PATH)
             if f.endswith('.csv') and f != 'customer_demographics.csv']
    return files


def move_to_archive(file):
    """Move processed file to archive folder"""
    if not os.path.exists(ARCHIVE_PATH):
        os.makedirs(ARCHIVE_PATH)
    shutil.move(os.path.join(LANDING_ZONE_PATH, file), os.path.join(ARCHIVE_PATH, file))


def save_to_bronze(df, path):
    """Save DataFrame to Bronze layer as Parquet (simulating Delta table)"""
    if not os.path.exists(os.path.dirname(path)):
        os.makedirs(os.path.dirname(path))
    
    # Add metadata columns for tracking
    df['_ingestion_timestamp'] = datetime.now()
    df['_source_file'] = 'bronze_layer_ingestion'
    
    # Save as Parquet (simulating Delta table)
    df.to_parquet(path, index=False)
    print(f"Saved {len(df)} records to Bronze layer at {path}")


def main():
    """Main Bronze layer ingestion process"""
    new_files = get_new_files()
    
    if not new_files:
        print("No new transaction files to process.")
        return
    
    print(f"Processing files: {new_files}")
    
    # Read and combine all new files
    all_data = []
    for file in new_files:
        file_path = os.path.join(LANDING_ZONE_PATH, file)
        df = pd.read_csv(file_path)
        all_data.append(df)
        print(f"Read {len(df)} records from {file}")
    
    # Combine all data
    if all_data:
        combined_df = pd.concat(all_data, ignore_index=True)
        print(f"Combined {len(combined_df)} total records")
        
        # Check if Bronze table exists
        bronze_file = os.path.join(BRONZE_PATH, 'transactions_bronze.parquet')
        
        if os.path.exists(bronze_file):
            # Append to existing Bronze table
            existing_df = pd.read_parquet(bronze_file)
            combined_df = pd.concat([existing_df, combined_df], ignore_index=True)
            print(f"Appended to existing Bronze table. Total records: {len(combined_df)}")
        
        # Save to Bronze layer
        save_to_bronze(combined_df, bronze_file)
        
        # Move processed files to archive
        for file in new_files:
            move_to_archive(file)
        print(f"Moved processed files to {ARCHIVE_PATH}")
    else:
        print("No data to process.")


if __name__ == "__main__":
    main() 