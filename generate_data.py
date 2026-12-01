"""
Generates a synthetic (messy) sales dataset: data/sales_data.csv

The data intentionally contains problems that the notebook cleans:
  - ~500 exact duplicate rows
  - missing values in several columns
  - dates stored as text and counts stored as floats (because of missing values)
  - inconsistent spacing / casing in the region column
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N_ORDERS = 10_000

catalog = {
    "Electronics":    {"Wireless Earbuds": 59, "Smart Watch": 129, "Bluetooth Speaker": 45, "Power Bank": 25, "Webcam": 49},
    "Clothing":       {"Denim Jacket": 70, "Running Shoes": 85, "Cotton T-Shirt": 18, "Hoodie": 42, "Backpack": 38},
    "Home & Kitchen": {"Air Fryer": 95, "Coffee Maker": 60, "Blender": 48, "Cookware Set": 110, "Vacuum Cleaner": 150},
    "Sports":         {"Yoga Mat": 22, "Dumbbell Set": 65, "Football": 20, "Tennis Racket": 55, "Cycling Helmet": 40},
    "Books":          {"Novel": 12, "Cookbook": 22, "Self-Help Book": 15, "Textbook": 60, "Comic Book": 9},
    "Beauty":         {"Face Cream": 28, "Perfume": 75, "Shampoo": 14, "Lipstick": 16, "Hair Dryer": 52},
}
regions = ["North", "South", "East", "West", "Central"]
region_weights = [0.18, 0.24, 0.20, 0.26, 0.12]
category_weights = [0.24, 0.20, 0.18, 0.14, 0.12, 0.12]

# Dates across 2024 with a seasonal bump in Nov/Dec
days = pd.date_range("2024-01-01", "2024-12-31")
day_weights = np.array([1.0 + (0.6 if d.month in (11, 12) else 0.0) + (0.2 if d.month in (5, 6) else 0.0) for d in days])
day_weights /= day_weights.sum()

categories = rng.choice(list(catalog), size=N_ORDERS, p=category_weights)
products = [rng.choice(list(catalog[c])) for c in categories]
base_price = np.array([catalog[c][p] for c, p in zip(categories, products)], dtype=float)

df = pd.DataFrame({
    "order_id": [f"ORD{100000 + i}" for i in range(N_ORDERS)],
    "order_date": rng.choice(days, size=N_ORDERS, p=day_weights),
    "region": rng.choice(regions, size=N_ORDERS, p=region_weights),
    "category": categories,
    "product": products,
    "quantity": rng.integers(1, 6, size=N_ORDERS),
    "unit_price": np.round(base_price * rng.uniform(0.92, 1.10, size=N_ORDERS), 2),
    "discount": rng.choice([0.0, 0.05, 0.10, 0.15, 0.20], size=N_ORDERS, p=[0.45, 0.2, 0.2, 0.1, 0.05]),
})
df["order_date"] = pd.to_datetime(df["order_date"]).dt.strftime("%Y-%m-%d")

# ---- make it messy ----
# messy region text
messy = rng.random(N_ORDERS) < 0.05
df.loc[messy, "region"] = df.loc[messy, "region"].map(lambda r: f"  {r.lower()} ")

# missing values
for col, frac in [("region", 0.015), ("quantity", 0.02), ("unit_price", 0.02), ("discount", 0.03)]:
    df.loc[rng.random(N_ORDERS) < frac, col] = np.nan

# duplicate rows
dupes = df.sample(500, random_state=1)
df = pd.concat([df, dupes], ignore_index=True).sample(frac=1, random_state=7).reset_index(drop=True)

df.to_csv("data/sales_data.csv", index=False)
print(f"Saved data/sales_data.csv with {len(df):,} rows")
