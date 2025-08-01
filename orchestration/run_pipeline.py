import sys
import os
import subprocess
import time
from datetime import datetime

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.data_generation import generate_incremental_data
from src.bronze_layer import main as bronze_main
from src.silver_layer import main as silver_main
from src.gold_layer import main as gold_main


def run_script(script_name, description):
    """Run a Python script and handle errors"""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"{'='*60}")
    
    try:
        # Import and run the main function directly
        if script_name == "data_generation":
            generate_incremental_data()
        elif script_name == "bronze_layer":
            bronze_main()
        elif script_name == "silver_layer":
            silver_main()
        elif script_name == "gold_layer":
            gold_main()
        else:
            print(f"Unknown script: {script_name}")
            return False
            
        print(f"✅ {description} completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error in {description}: {str(e)}")
        return False


def main():
    """Main orchestration function"""
    print("🚀 Starting Financial Data Lakehouse Pipeline")
    print(f"📅 Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Define pipeline stages
    pipeline_stages = [
        ("data_generation", "Data Generation (Incremental)"),
        ("bronze_layer", "Bronze Layer (Data Ingestion)"),
        ("silver_layer", "Silver Layer (Data Transformation & Cleansing)"),
        ("gold_layer", "Gold Layer (Data Aggregation & Modeling)")
    ]
    
    # Run each stage
    for stage, description in pipeline_stages:
        success = run_script(stage, description)
        if not success:
            print(f"\n❌ Pipeline failed at: {description}")
            return False
        
        # Small delay between stages
        time.sleep(2)
    
    print(f"\n{'='*60}")
    print("🎉 Pipeline completed successfully!")
    print(f"📅 Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*60}")
    
    return True


def run_incremental_pipeline():
    """Run the pipeline with new incremental data"""
    print("🔄 Running incremental pipeline...")
    
    # Generate new incremental data
    print("\n📊 Generating new incremental data...")
    generate_incremental_data()
    
    # Run the full pipeline
    return main()


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Financial Data Lakehouse Pipeline")
    parser.add_argument("--incremental", action="store_true", 
                       help="Generate new incremental data and run pipeline")
    
    args = parser.parse_args()
    
    if args.incremental:
        run_incremental_pipeline()
    else:
        main() 