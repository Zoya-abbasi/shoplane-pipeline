import pandas as pd
import numpy as np

# Load raw data
df = pd.read_csv("data/raw/orders_raw.csv")

# Remove duplicate orders
clean_df = df.drop_duplicates(subset="order_id", keep="first").copy()

# Standardize city names
clean_df["city"] = (
    clean_df["city"].str.strip().str.lower()
    .replace({"khi": "Karachi", "lhr": "Lahore", "isb": "Islamabad"})
    .str.title()
)

# Standardize categories
clean_df["category"] = clean_df["category"].str.strip().str.title()

# Fix invalid quantities
clean_df.loc[clean_df["quantity"] < 1, "quantity"] = np.nan
clean_df["quantity"] = clean_df["quantity"].fillna(clean_df["quantity"].median())

# Fix invalid ratings
clean_df.loc[~clean_df["rating"].between(1, 5), "rating"] = np.nan

# Clean unit prices
clean_df["unit_price"] = pd.to_numeric(
    df.loc[clean_df.index, "unit_price"]
    .str.replace("Rs", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip(),
    errors="coerce"
)
clean_df["unit_price"] = clean_df["unit_price"].fillna(clean_df["unit_price"].median())

# Standardize dates
clean_df["order_date"] = pd.to_datetime(
    clean_df["order_date"], format="mixed", dayfirst=True, errors="coerce"
)

# Fill missing delivery days
clean_df["delivery_days"] = clean_df["delivery_days"].fillna(
    clean_df["delivery_days"].median()
)

# Convert numeric columns to integers
clean_df["quantity"] = clean_df["quantity"].astype(int)
clean_df["unit_price"] = clean_df["unit_price"].astype(int)
clean_df["delivery_days"] = clean_df["delivery_days"].astype(int)

# Calculate order value
clean_df["order_value"] = clean_df["quantity"] * clean_df["unit_price"]

# Save cleaned data
clean_df.to_csv("data/clean/orders_clean.csv", index=False)

print("Pipeline completed successfully!")
print("Original rows:", len(df))
print("Cleaned rows:", len(clean_df))
print("Duplicate orders removed:", len(df) - len(clean_df))