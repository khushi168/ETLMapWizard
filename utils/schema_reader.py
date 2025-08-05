from utils.db_connection import get_engine
from sqlalchemy import text
import pandas as pd 

def get_table_schema(table_name: str, schema_name: str = "public"):
    #fetched column names and data types for a given table
    engine=get_engine()
    query=text("""
        SELECT column_name, data_type
        FROM information_schema.columns
        WHERE table_schema = :schema_name
        AND table_name = :table_name
        ORDER BY ordinal_position;
    """)
    with engine.connect() as conn:
        result=conn.execute(query, {
            "schema_name": schema_name,
            "table_name": table_name
        })
        columns=result.fetchall()
        
    df=pd.DataFrame(columns, columns=['column_name', 'data_type'])
    return df

import os

def get_csv_schema(file_path: str):
    """
    Reads a CSV file and returns a DataFrame with column names and inferred data types.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"❌ File not found: {file_path}")

    df = pd.read_csv(file_path, nrows=100)  # read only first 100 rows for schema inference
    schema = pd.DataFrame({
        "column_name": df.columns,
        "inferred_dtype": df.dtypes.astype(str)
    })
    return schema

