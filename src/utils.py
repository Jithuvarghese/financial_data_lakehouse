from pyspark.sql import SparkSession
import os
from config.settings import BRONZE_PATH, SILVER_PATH, GOLD_PATH, LANDING_ZONE_PATH

def get_spark_session(app_name="FinancialDataLakehouse"):
    return SparkSession.builder \
        .appName(app_name) \
        .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
        .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog") \
        .getOrCreate()

def get_data_paths():
    return {
        "bronze": BRONZE_PATH,
        "silver": SILVER_PATH,
        "gold": GOLD_PATH,
        "landing_zone": LANDING_ZONE_PATH
    } 