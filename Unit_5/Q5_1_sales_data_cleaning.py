# Name: Abhishek Yadav
# Roll Number: 10063
# Unit: 5
# Question Number: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd

def main():
    records = [
        [1001, "2026-01-02", "North", "Electronics", "Mouse", 4, 500],
        [1002, "2026-01-03", "South", "Books", "Python Guide", 3, 350],
        [1003, "2026-01-04", "East", "Furniture", "Chair", 2, 2200],
        [1004, "2026-01-05", "West", "Electronics", "Keyboard", 5, 900],
        [1005, "2026-01-06", "North", "Books", "Notebook", 10, 60],
        [1006, "2026-01-07", "South", "Electronics", "Headphones", None, 1500],
        [1007, "2026-01-08", "East", "Books", "Python Guide", 2, None],
        [1008, "2026-01-09", "West", "Furniture", "Desk", 1, 5500],
        [1009, "2026-01-10", "North", "Electronics", "USB Cable", 8, 150],
        [1010, "2026-01-11", "South", "Furniture", "Lamp", 3, 700],
        [1011, "2026-01-12", "East", "Electronics", "Monitor", 2, 8500],
        [1012, "2026-01-13", "West", "Books", "Notebook", 6, 60],
        [1013, "2026-01-14", "North", "Furniture", "Shelf", 1, 3000],
        [1014, "2026-01-15", "South", "Electronics", "Mouse", 5, 500],
        [1015, "2026-01-16", "East", "Books", "Data Science", 2, 650],
        [1001, "2026-01-02", "North", "Electronics", "Mouse", 4, 500],
        [1004, "2026-01-05", "West", "Electronics", "Keyboard", 5, 900],
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    df = pd.DataFrame(records, columns=columns)
    df.to_csv("sales_raw.csv", index=False)

    print("RAW DATA")
    print(df.to_string(index=False))
    print("\nMissing values before cleaning:\n", df.isna().sum())

    df = df.drop_duplicates().copy()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Date"] = pd.to_datetime(df["Date"])

    # Series arithmetic creates Total_Sales; both Series share the same index.
    units = df["Units_Sold"]
    price = df["Unit_Price"]
    df["Total_Sales"] = units * price

    print("\nCLEANED DATA")
    print(df.to_string(index=False))
    print("\nFiltered using loc (North region):")
    print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
    print("\nFiltered using iloc (first five rows):")
    print(df.iloc[:5, :])

    print("\nGROUPED SUMMARY BY REGION")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nGROUPED SUMMARY BY CATEGORY")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nDESCRIPTIVE STATISTICS")
    print(df.describe(include="all").to_string())

    df.to_csv("sales_cleaned.csv", index=False)
    print("\nSaved sales_raw.csv and sales_cleaned.csv.")

if __name__ == "__main__":
    main()
