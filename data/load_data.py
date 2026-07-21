import pandas as pd
from sqlalchemy import create_engine

# --- Connection to Postgres running in Docker ---
# host=localhost because we're connecting from WSL2 to the container's exposed port
engine = create_engine("postgresql+psycopg2://g11admin:ChangeMe123!@localhost:5433/salesdb")

# --- Load CSV ---
csv_path = "product_sales_dataset_final.csv"
print("Reading CSV...")
df = pd.read_csv(csv_path)

# Clean up column names: lowercase, strip spaces, replace spaces with underscores
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
print("Columns found:", list(df.columns))
print(f"Row count: {len(df)}")

# --- Write to Postgres ---
print("Writing to Postgres (this may take a minute for 200k rows)...")
df.to_sql(
    "sales",
    engine,
    if_exists="replace",   # overwrite table if it already exists
    index=False,
    chunksize=5000,        # insert in batches for speed
    method="multi"
)

print("Done. Data loaded into table 'sales'.")
