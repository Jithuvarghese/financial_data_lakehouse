import pandas as pd
from sqlalchemy import create_engine

def export_to_mysql(df, table_name, mysql_url, if_exists='replace'):
    """
    Export a pandas DataFrame to a MySQL table.
    Args:
        df: pandas DataFrame
        table_name: str, name of the MySQL table
        mysql_url: str, SQLAlchemy connection string
        if_exists: str, 'replace' or 'append'
    """
    engine = create_engine(mysql_url)
    df.to_sql(table_name, con=engine, if_exists=if_exists, index=False)
    engine.dispose()
    print(f"Exported {len(df)} records to MySQL table '{table_name}'") 