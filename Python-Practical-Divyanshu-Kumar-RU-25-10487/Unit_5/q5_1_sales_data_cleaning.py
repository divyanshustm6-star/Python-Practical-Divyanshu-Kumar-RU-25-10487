"""
Name: Divyanshu Kumar
Roll Number: RU-25-10487
Unit: 5
Question Number: 5.1 - End-to-End Sales Data Cleaning & Aggregation
"""

import numpy as np
import pandas as pd


def main() -> None:
    data = {
        "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 102, 105],
        "Date": pd.date_range("2026-11-01", periods=15).tolist() + [pd.Timestamp("2026-11-02"), pd.Timestamp("2026-11-05")],
        "Region": ["North", "South", "East", "West", "North", None, "East", "West", "South", "North", "East", "South", "West", "North", "East", "South", "North"],
        "Category": ["Tech", "Office", "Tech", "Furniture", "Tech", "Office", "Furniture", "Tech", "Office", "Tech", "Office", "Furniture", "Tech", "Office", "Tech", "Office", "Tech"],
        "Product": ["Mouse", "Chair", "Keyboard", "Desk", "Monitor", "Paper", "Lamp", "Laptop", "Pen", "Webcam", "Binder", "Shelf", "Router", "Notebook", "SSD", "Chair", "Monitor"],
        "Units_Sold": [5, 2, np.nan, 1, 3, 10, 4, 2, 15, np.nan, 8, 2, 3, 12, 4, 2, 3],
        "Unit_Price": [600, 3500, 1200, 8000, 12000, 250, 900, 55000, 50, 2200, 300, 4500, 3200, 180, 4800, 3500, 12000],
    }

    df = pd.DataFrame(data)
    print(f"Raw shape: {df.shape}")
    df = df.drop_duplicates()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print("\nCleaned shape:", df.shape)
    print("\nHigh-value orders (loc, Total_Sales > 10000):")
    print(df.loc[df["Total_Sales"] > 10000, ["Order_ID", "Region", "Product", "Total_Sales"]])

    print("\nGrouped Summary by Region & Category:")
    grouped = df.groupby(["Region", "Category"])["Total_Sales"].agg(["sum", "mean", "count"])
    print(grouped)

    print("\nStatistical Summary:")
    print(df.describe())


if __name__ == "__main__":
    main()
