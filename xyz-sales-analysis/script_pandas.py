import sqlite3
import pandas as pd

# Connect to DB
conn = sqlite3.connect("sales.db")

# Load tables
customer_df = pd.read_sql("SELECT * FROM Customer", conn)
sales_df    = pd.read_sql("SELECT * FROM Sales", conn)
orders_df   = pd.read_sql("SELECT * FROM Orders", conn)
items_df    = pd.read_sql("SELECT * FROM Items", conn)

# Merge data
merged_df = (
    customer_df
    .merge(sales_df, on="customer_id")
    .merge(orders_df, on="sales_id")
    .merge(items_df, on="item_id")
)

# Filter: Age 18–35 and non-null quantities
filtered = merged_df[
    (merged_df["age"].between(18, 35)) & 
    (merged_df["quantity"].notnull())
]

# Group and sum
result = (
    filtered.groupby(["customer_id", "age", "item_name"], as_index=False)
    .agg({"quantity": "sum"})
)

# Remove zero quantities
result = result[result["quantity"] > 0]

# Rename columns
result.rename(columns={
    "customer_id": "Customer",
    "age": "Age",
    "item_name": "Item",
    "quantity": "Quantity"
}, inplace=True)

# Save to CSV
result.to_csv("output_pandas.csv", sep=";", index=False)

conn.close()
print("✅ Pandas solution completed. File: output_pandas.csv")
