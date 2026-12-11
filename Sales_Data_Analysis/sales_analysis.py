import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
# 1. Load Dataset
df = pd.read_csv("SampleSuperstore.csv")
print("========== SALES DATA ANALYSIS ==========")
# 2. Display First 5 Rows
print("\nFirst 5 Rows:")
print(df.head())
# 3. Dataset Information
print("\nDataset Shape:")
print(df.shape)
print("\nColumn Names:")
print(df.columns.tolist())
print("\nDataset Information:")
df.info()
# 4. Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())
# 5. Check Duplicate Rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())
# 6. Data Cleaning
df = df.drop_duplicates()
df = df.dropna()
print("\nDataset Shape After Cleaning:")
print(df.shape)
# 7. Overall Sales and Profit
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_quantity = df["Quantity"].sum()
print("\nTotal Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Quantity Sold:", total_quantity)
# 8. Top Selling Products (Sub-Categories)
top_products = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False)
print("\nTop 5 Selling Products:")
print(top_products.head())
# 9. Sales by City
city_sales = df.groupby("City")["Sales"].sum().sort_values(ascending=False)
print("\nTop 5 Cities by Sales:")
print(city_sales.head())
# 10. Sales by Category
category_sales = df.groupby("Category")["Sales"].sum()
print("\nSales by Category:")
print(category_sales)
# 11. Profit by Category
category_profit = df.groupby("Category")["Profit"].sum()
print("\nProfit by Category:")
print(category_profit)
# 12. Sales Visualization
plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.show()
# 13. Top 5 Products Visualization
plt.figure(figsize=(8, 5))
top_products.head().plot(kind="bar")
plt.title("Top 5 Selling Products")
plt.xlabel("Sub-Category")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("top_products.png")
plt.show()
# 14. Top 5 Cities Visualization
plt.figure(figsize=(9, 5))
city_sales.head().plot(kind="bar")
plt.title("Top 5 Cities by Sales")
plt.xlabel("City")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("sales_by_city.png")
plt.show()
print("\n========== ANALYSIS COMPLETED SUCCESSFULLY ==========")
