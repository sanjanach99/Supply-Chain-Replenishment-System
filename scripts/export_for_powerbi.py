import sqlite3
import pandas as pd

DATABASE_PATH = '../database/supply_chain.db'
print("🚀 Exporting active SQL analytical views to CSV for Power BI ingestion...")

conn = sqlite3.connect(DATABASE_PATH)

# Fetch our two custom analytical views
df_replenishment = pd.read_sql_query("SELECT * FROM vw_replenishment_alerts;", conn)
df_fifo = pd.read_sql_query("SELECT * FROM vw_fifo_picklists;", conn)

# Write them directly to our data directory
df_replenishment.to_csv('../data/processed_replenishment.csv', index=False)
df_fifo.to_csv('../data/processed_fifo.csv', index=False)

conn.close()
print("🎉 Done! Files saved as 'processed_replenishment.csv' and 'processed_fifo.csv'.")