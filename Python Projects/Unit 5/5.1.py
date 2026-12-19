import pandas as pd
import numpy as np

# Create Sales Dataset
data = {
    "Order_ID": range(101, 116),
    "Date": pd.date_range("2026-12-01", periods=15),
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East"
    ],
    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food"
    ],
    "Product": [
        "Laptop", "Shirt", "Rice", "Mobile", "Jeans",
        "Wheat", "Tablet", "Shoes", "Sugar", "Laptop",
        "Jacket", "Oil", "Mobile", "Jeans", "Rice"
    ],
    "Units_Sold": [
        5, 10, np.nan, 8, 12,
        15, 6, 9, 20, 4,
        7, 11, 5, np.nan, 18
    ],
    "Unit_Price": [
        50000, 800, 60, 20000, np.nan,
        50, 15000, 1200, 45, 50000,
        2500, 150, 20000, 800, 60
    ]
}

df = pd.DataFrame(data)

# Add two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Dataset:")
print(df)

# Remove Duplicate Rows
df.drop_duplicates(inplace=True)

print("\nDataset After Removing Duplicates:")
print(df)

# Handle Missing Values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

# Calculate Total Sales using Series Arithmetic
units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\nCleaned Dataset:")
print(df)

# Filtering using loc
print("\nSales from North Region:")
print(df.loc[df["Region"] == "North"])

# Filtering using iloc
print("\nFirst Five Transactions:")
print(df.iloc[0:5])

# GroupBy Region
print("\nRegion-wise Sales Summary:")
region_summary = df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
)

print(region_summary)

# GroupBy Category
print("\nCategory-wise Sales Summary:")
category_summary = df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
)

print(category_summary)

# Statistical Description
print("\nStatistical Description:")
print(df.describe())

# Save Cleaned Dataset
df.to_csv("cleaned_sales_data.csv", index=False)

print("\nSales Data Analysis Completed Successfully!")
print("Cleaned dataset saved as cleaned_sales_data.csv")