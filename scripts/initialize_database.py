import sqlite3
import pandas as pd
import os

# Define file system paths relative to the scripts folder
DATABASE_PATH = '../database/supply_chain.db'
DATA_DIR = '../data/'

print("🗄️ Initializing local SQLite Relational Database Engine...\n")

# Connect to SQLite database (It will create the file if it does not exist yet)
conn = sqlite3.connect(DATABASE_PATH)
cursor = conn.cursor()

# Enable Foreign Key support in SQLite
cursor.execute("PRAGMA foreign_keys = ON;")

# ==============================================================================
# 1. CREATE RELATIONAL TABLES
# ==============================================================================
print("Step 1: Building relational table schemas...")

# Table A: Products Master
cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    sku_id TEXT PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT,
    unit_cost REAL,
    unit_price REAL,
    supplier_lead_time_days INTEGER,
    abc_class TEXT CHECK(abc_class IN ('A', 'B', 'C'))
);
""")

# Table B: Sales Transactions
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    order_id INTEGER PRIMARY KEY,
    order_date TEXT,
    sku_id TEXT,
    warehouse_id TEXT,
    quantity_sold INTEGER,
    FOREIGN KEY (sku_id) REFERENCES products(sku_id)
);
""")

# Table C: Warehouse Inventory Snapshot
cursor.execute("""
CREATE TABLE IF NOT EXISTS inventory (
    sku_id TEXT,
    warehouse_id TEXT,
    current_stock INTEGER,
    minimum_capacity INTEGER,
    maximum_capacity INTEGER,
    PRIMARY KEY (sku_id, warehouse_id),
    FOREIGN KEY (sku_id) REFERENCES products(sku_id)
);
""")

# Table D: Warehouse Inbound Batches (FIFO tracks)
cursor.execute("""
CREATE TABLE IF NOT EXISTS warehouse_batches (
    batch_id TEXT PRIMARY KEY,
    sku_id TEXT,
    warehouse_id TEXT,
    date_received TEXT,
    available_quantity INTEGER,
    FOREIGN KEY (sku_id, warehouse_id) REFERENCES inventory(sku_id, warehouse_id)
);
""")

conn.commit()

# ==============================================================================
# 2. POPULATE SQL TABLES FROM CSV DATA
# ==============================================================================
print("Step 2: Transferring flat CSV files into SQL database engine tables...")

# Load target DataFrames
df_products = pd.read_csv(os.path.join(DATA_DIR, 'sku_master.csv'))
df_sales = pd.read_csv(os.path.join(DATA_DIR, 'sales_transactions.csv'))
df_inventory = pd.read_csv(os.path.join(DATA_DIR, 'inventory_status.csv'))
df_batches = pd.read_csv(os.path.join(DATA_DIR, 'warehouse_batches.csv'))

# Stream clean chunks directly into our active SQLite schema
df_products.to_sql('products', conn, if_exists='append', index=False)
df_sales.to_sql('sales', conn, if_exists='append', index=False)
df_inventory.to_sql('inventory', conn, if_exists='append', index=False)
df_batches.to_sql('warehouse_batches', conn, if_exists='append', index=False)

conn.commit()

# ==============================================================================
# 3. VERIFY DATA MIGRATION STATUS
# ==============================================================================
print("\nStep 3: Verification Check — Row counts inside SQL:")
tables = ['products', 'sales', 'inventory', 'warehouse_batches']
for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table};")
    count = cursor.fetchone()[0]
    print(f"   📊 Table '{table}' successfully verified with {count} records.")

# Close connection safely
conn.close()
print("\n🎉 Success! Phase 2 Complete. Your relational database is live.")