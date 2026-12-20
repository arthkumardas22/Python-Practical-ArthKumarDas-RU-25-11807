# Name: Arth Kumar Das
# Roll Number: RU-25-11807
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                 1011, 1012, 1013, 1014, 1015, 1003, 1010],
    "Date": ["2026-01-05", "2026-01-12", "2026-02-03", "2026-02-18", "2026-03-07",
             "2026-03-21", "2026-04-02", "2026-04-15", "2026-05-09", "2026-05-23",
             "2026-06-01", "2026-06-14", "2026-07-04", "2026-07-19", "2026-08-02",
             "2026-02-03", "2026-05-23"],
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West", "North",
               np.nan, "East", "West", "North", "South", "East", "East", np.nan],
    "Category": ["Electronics", "Clothing", "Electronics", "Grocery", "Clothing", "Grocery",
                 "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", np.nan,
                 "Electronics", "Grocery", "Clothing", "Electronics", "Electronics"],
    "Product": ["Laptop", "Jacket", "Phone", "Rice", "Jeans", "Oil", "Tablet", "Shirt",
                "Flour", "Camera", "Dress", "Sugar", "Monitor", "Tea", "Shoes", "Phone", "Camera"],
    "Units_Sold": [5, 12, 8, 50, np.nan, 30, 6, 20, 45, 4, 15, 40, 7, 35, np.nan, 8, 4],
    "Unit_Price": [55000, 2500, 30000, 60, 1800, 150, np.nan, 900, 45, 40000, 2200, 50, 12000, np.nan, 3000, 30000, 40000],
}

df = pd.DataFrame(data)
df["Date"] = pd.to_datetime(df["Date"])

print("=== RAW DATA (with NaN & duplicates) ===")
print(df, "\n")
print("Missing values:\n", df.isna().sum(), "\n")
print("Duplicate rows:", df.duplicated().sum())

# 1. Remove duplicates
df = df.drop_duplicates().reset_index(drop=True)
print("Rows after dropping duplicates:", len(df), "\n")

# 2. Impute: numeric -> median, categorical -> mode
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])

print("Missing values after cleaning:\n", df.isna().sum(), "\n")

# 3. Total_Sales via Series arithmetic (aligned on index)
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# 4. loc / iloc filtering
print("=== loc: Electronics orders with sales > 100000 ===")
print(df.loc[(df["Category"] == "Electronics") & (df["Total_Sales"] > 100000),
             ["Order_ID", "Product", "Total_Sales"]], "\n")
print("=== iloc: first 3 rows, columns 0-4 ===")
print(df.iloc[:3, :5], "\n")

# 5. Grouped summaries
print("=== Sales by Region ===")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
print("=== Sales by Category ===")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")

print("=== describe() ===")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned data to cleaned_sales.csv")
