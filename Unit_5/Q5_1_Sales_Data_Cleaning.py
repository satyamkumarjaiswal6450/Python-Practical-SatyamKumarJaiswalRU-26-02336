# Name: Satyam Kumar Jaiswal
# Roll Number: RU-26-02336
# Unit: 5 | Question: 5.1
# Topic: End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def main():
    data = [
        [1001, "2026-01-01", "North", "Electronics", "Mouse", 2, 500],
        [1002, "2026-01-02", "South", "Clothing", "Shirt", 3, 700],
        [1003, "2026-01-03", "East", "Grocery", "Rice", 5, 80],
        [1004, "2026-01-04", "West", "Electronics", "Keyboard", 1, 1200],
        [1005, "2026-01-05", "North", "Clothing", "Jeans", 2, 900],
        [1006, "2026-01-06", "South", "Grocery", "Oil", 4, 150],
        [1007, "2026-01-07", "East", "Electronics", "Mouse", 3, 500],
        [1008, "2026-01-08", "West", "Clothing", "Shirt", 2, 700],
        [1009, "2026-01-09", "North", "Grocery", "Rice", 6, 80],
        [1010, "2026-01-10", "South", "Electronics", "Keyboard", 1, 1200],
        [1011, "2026-01-11", "East", "Clothing", "Jeans", 1, 900],
        [1012, "2026-01-12", "West", "Grocery", "Oil", 3, 150],
        [1013, "2026-01-13", "North", "Electronics", "Mouse", None, 500],
        [1014, "2026-01-14", "South", "Clothing", "Shirt", 2, None],
        [1015, "2026-01-15", "East", "Grocery", "Rice", 4, 80],
        [1001, "2026-01-01", "North", "Electronics", "Mouse", 2, 500],
        [1002, "2026-01-02", "South", "Clothing", "Shirt", 3, 700]
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(data, columns=columns)
    print("Original DataFrame:")
    print(df)

    df = df.drop_duplicates().copy()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print("\nCleaned DataFrame:")
    print(df.to_string(index=False))
    print("\nFirst five rows using loc:")
    print(df.loc[df.index < 5])
    print("\nFirst five rows using iloc:")
    print(df.iloc[:5])

    print("\nRegion-wise summary:")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nCategory-wise summary:")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nDescriptive statistics:")
    print(df.describe(include="all"))

    df.to_csv(BASE_DIR / "cleaned_sales.csv", index=False)
    print("\nSaved cleaned_sales.csv")

if __name__ == "__main__":
    main()
