import pandas as pd
import sqlite3

df = pd.read_csv("data.csv")
conn = sqlite3.connect("mydata.db")
df.to_sql("mytable", conn, if_exists="replace", index=False)
print("Loaded", len(df), "rows. Columns:", list(df.columns))
conn.close()