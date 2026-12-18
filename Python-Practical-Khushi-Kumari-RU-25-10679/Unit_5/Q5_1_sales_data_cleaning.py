# Name: Khushi Kumari
# Roll Number: RU-25-10679
# Unit: 5
# Question Number: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
from pathlib import Path

OUTPUT = Path(__file__).with_name("sales_cleaned.csv")

def main():
    data = {
        "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008,
                     1009, 1010, 1011, 1012, 1013, 1014, 1015, 1003, 1008],
        "Date": ["2026-01-02", "2026-01-03", "2026-01-04", "2026-01-05", None,
                 "2026-01-07", "2026-01-08", "2026-01-09", "2026-01-10",
                 "2026-01-11", "2026-01-12", "2026-01-13", "2026-01-14",
                 "2026-01-15", "2026-01-16", "2026-01-04", "2026-01-09"],
        "Region": ["North", "South", "East", "West", "North", "South", "East",
                   "West", "North", "South", None, "West", "East", "North",
                   "South", "East", "West"],
        "Category": ["Electronics", "Furniture", "Clothing", "Electronics",
                     "Furniture", "Clothing", "Electronics", "Furniture",
                     "Clothing", "Electronics", "Furniture", "Clothing",
                     "Electronics", "Furniture", "Clothing", "Clothing", "Furniture"],
        "Product": ["Phone", "Chair", "Shirt", "Laptop", "Desk", "Shoes",
                    "Tablet", "Sofa", "Jeans", "Camera", "Table", "Jacket",
                    "Monitor", "Lamp", "Scarf", "Shoes", "Sofa"],
        "Units_Sold": [2, 1, 4, 1, None, 3, 2, 1, 5, 2, 1, 3, 2, 2, 4, 4, 1],
        "Unit_Price": [15000, 7000, 800, 55000, 12000, 2500, 18000, 30000,
                       1600, 22000, 9000, 3200, 14000, 1800, 600, 800, 30000]
    }
    df = pd.DataFrame(data)
    print("ORIGINAL DATA")
    print(df.to_string(index=False))

    df = df.drop_duplicates()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Date"] = df["Date"].fillna("2026-01-01")

    # Series arithmetic and index alignment are used to calculate sales.
    units = df["Units_Sold"]
    price = df["Unit_Price"]
    df["Total_Sales"] = units.mul(price)

    print("\nCLEANED DATA")
    print(df.to_string(index=False))
    print("\nRows selected using loc (North region):")
    print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
    print("\nFirst five rows using iloc:")
    print(df.iloc[:5])

    print("\nGROUPED SUMMARY BY REGION")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nGROUPED SUMMARY BY CATEGORY")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nDESCRIPTIVE STATISTICS")
    print(df.describe(include="all"))
    df.to_csv(OUTPUT, index=False)
    print(f"\nCleaned dataset saved as {OUTPUT.name}")

if __name__ == "__main__":
    main()
