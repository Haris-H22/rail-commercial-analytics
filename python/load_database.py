import pandas as pd
import sqlite3

df = pd.read_csv(
    "data/processed/rail_commercial_analysis.csv"
)

connection = sqlite3.connect(
    "data/rail_commercial.db"
)

df.to_sql(
    "rail_commercial",
    connection,
    if_exists="replace",
    index=False
)

connection.close()