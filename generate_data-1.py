import pandas as pd
import numpy as np

np.random.seed(42)

regions = ["North", "South", "East", "West"]
categories = ["Electronics", "Furniture", "Clothing", "Food & Beverage", "Office Supplies"]
segments = ["Consumer", "Corporate", "Home Office"]

dates = pd.date_range("2023-01-01", "2024-12-31", freq="D")

rows = []
order_id = 100000

# base seasonal and trend multipliers
for d in dates:
    month = d.month
    year = d.year
    # seasonality: higher sales Nov/Dec, dip in Feb
    season = 1.0 + 0.35 * np.sin((month - 3) / 12 * 2 * np.pi) + (0.5 if month in (11, 12) else 0)
    # yearly growth
    trend = 1.0 if year == 2023 else 1.18
    # number of orders that day
    n_orders = np.random.poisson(6 * season * trend)
    for _ in range(n_orders):
        region = np.random.choice(regions, p=[0.28, 0.24, 0.26, 0.22])
        category = np.random.choice(categories, p=[0.28, 0.16, 0.22, 0.20, 0.14])
        segment = np.random.choice(segments, p=[0.55, 0.30, 0.15])

        base_price = {
            "Electronics": 320, "Furniture": 260, "Clothing": 55,
            "Food & Beverage": 30, "Office Supplies": 45
        }[category]
        margin = {
            "Electronics": 0.18, "Furniture": 0.22, "Clothing": 0.35,
            "Food & Beverage": 0.28, "Office Supplies": 0.30
        }[category]

        units = max(1, int(np.random.gamma(2, 2)))
        unit_price = round(base_price * np.random.uniform(0.8, 1.25), 2)
        sales = round(unit_price * units, 2)
        discount = round(np.random.choice([0, 0.05, 0.1, 0.15, 0.2], p=[0.5, 0.2, 0.15, 0.1, 0.05]), 2)
        net_sales = round(sales * (1 - discount), 2)
        profit = round(net_sales * margin * np.random.uniform(0.85, 1.15), 2)

        order_id += 1
        rows.append({
            "Order_ID": f"ORD-{order_id}",
            "Order_Date": d.strftime("%Y-%m-%d"),
            "Region": region,
            "Category": category,
            "Segment": segment,
            "Units_Sold": units,
            "Unit_Price": unit_price,
            "Discount": discount,
            "Sales": net_sales,
            "Profit": profit,
        })

df = pd.DataFrame(rows)
df.to_csv("Sales_Financial_Dataset.csv", index=False)
print(df.shape)
print(df.head())
print(df["Order_Date"].min(), df["Order_Date"].max())
