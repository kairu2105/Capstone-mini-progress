import pandas as pd
import sqlite3
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

def extract(path):
    logging.info(f"Extracting data from {path}")
    df = pd.read_csv(path)
    logging.info(f"Extracted {len(df)} rows")
    return df

def transform(df):
    logging.info("Starting transform step")
    
    before = len(df)
    df = df.drop_duplicates()
    logging.info(f"Dropped {before - len(df)} duplicate rows")
    
    missing_age = df["Age"].isna().sum()
    logging.info(f"Found {missing_age} missing Age values, filling with median")
    df["Age"] = df["Age"].fillna(df["Age"].median())
    
    assert df["Survived"].isin([0, 1]).all(), "Survived column has unexpected values!"
    logging.info("Validation passed: Survived column only contains 0/1")
    
    return df
def load(df, db_path, table_name):
    logging.info(f"Loading {len(df)} rows into {db_path} ({table_name})")
    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    conn.close()
    logging.info("Load complete")

if __name__ == "__main__":
    df = extract("data.csv")
    df = transform(df)
    load(df, "mydata_clean.db", "cleaned_titanic")
    logging.info("Pipeline finished successfully")
    