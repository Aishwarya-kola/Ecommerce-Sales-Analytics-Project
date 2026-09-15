import pandas as pd

df = pd.read_csv("sales_data.csv")

print(df)

print("\nDataset Information:")
print(df.info())

print("\nBasic Statistics:")
print(df.describe())

# Calculate Sales and Profit

df["Sales"] = df["Quantity"] * df["Price"]
df["Profit"] = df["Quantity"] * (df["Price"] - df["Cost"])

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

print("\nTotal Sales:", total_sales)
print("Total Profit:", total_profit)

product_profit = df.groupby("Product")["Profit"].sum().sort_values(ascending=False)

print("\nProfit by Product:")
print(product_profit)

print("\nHighest Profit Product:")
print(product_profit.idxmax())

city_sales = df.groupby("City")["Sales"].sum().sort_values(ascending=False)

print("\nSales by City:")
print(city_sales)

print("\nHighest Sales City:")
print(city_sales.idxmax())

category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)

print("\nSales by Category:")
print(category_sales)

print("\nHighest Sales Category:")
print(category_sales.idxmax())

df["Date"] = pd.to_datetime(df["Date"])

monthly_sales = df.groupby(df["Date"].dt.month)["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

import matplotlib.pyplot as plt

plt.bar(monthly_sales.index, monthly_sales.values)

plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Monthly Sales")

plt.show()

# Product-wise Sales Chart

product_sales = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
plt.bar(product_sales.index, product_sales.values)

plt.xlabel("Product")
plt.ylabel("Sales")
plt.title("Product-wise Sales")

plt.xticks(rotation=45)
plt.tight_layout()

# City-wise Sales Chart

plt.figure(figsize=(8, 5))
plt.bar(city_sales.index, city_sales.values)

plt.xlabel("City")
plt.ylabel("Sales")
plt.title("City-wise Sales")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Category-wise Sales Chart

plt.figure(figsize=(8, 5))
plt.bar(category_sales.index, category_sales.values)

plt.xlabel("Category")
plt.ylabel("Sales")
plt.title("Category-wise Sales")

plt.tight_layout()
plt.show()

# Profit-wise Sales Chart

plt.figure(figsize=(10,5))
plt.bar(product_profit.index, product_profit.values)

plt.xlabel("Product")
plt.ylabel("Profit")
plt.title("Profit-wise Product")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Category-wise Sales Chart

plt.figure(figsize=(8, 5))
plt.bar(category_sales.index, category_sales.values)

plt.xlabel("Category")
plt.ylabel("Sales")
plt.title("Category-wise Sales")

plt.tight_layout()
plt.show()

# Category-wise Sales Chart

plt.figure(figsize=(8, 5))
plt.bar(category_sales.index, category_sales.values)

plt.xlabel("Category")
plt.ylabel("Sales")
plt.title("Category-wise Sales")

plt.tight_layout()
plt.show()

# Quantity Sold by Product

product_quantity = df.groupby("Product")["Quantity"].sum().sort_values(ascending=False)

print("\nQuantity Sold by Product:")
print(product_quantity)

plt.figure(figsize=(10, 5))
plt.bar(product_quantity.index, product_quantity.values)

plt.xlabel("Product")
plt.ylabel("Quantity")
plt.title("Quantity Sold by Product")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Profit Margin

df["Profit_Margin"] = (df["Profit"] / df["Sales"]) * 100

profit_margin = df.groupby("Product")["Profit_Margin"].mean().sort_values(ascending=False)

print("\nProfit Margin by Product:")
print(profit_margin)

plt.figure(figsize=(10, 5))
plt.bar(profit_margin.index, profit_margin.values)

plt.xlabel("Product")
plt.ylabel("Profit Margin (%)")
plt.title("Profit Margin by Product")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# Save Cleaned Dataset

df.to_csv("sales_data_cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")  