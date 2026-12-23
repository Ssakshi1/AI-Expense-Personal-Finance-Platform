
import pandas as pd

# Load dataset
df = pd.read_csv("data/transactions.csv")

# Display first 5 rows
print("First 5 Transactions:")
print(df.head())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Total expenses
print("\nTotal Expenses:")
print(df["Amount"].sum())

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing values
df = df.dropna()

# Convert Date column into datetime
df["Date"] = pd.to_datetime(df["Date"])

# Display cleaned data
print("\nCleaned Dataset:")
print(df)

print("\nFinal Dataset Shape:")
print(df.shape)

# Expense analysis by category

category_expenses = df.groupby("Category")["Amount"].sum()

print("\nCategory Wise Expenses:")
print(category_expenses)

# Highest spending category

print("\nHighest Spending Category:")
print(category_expenses.idxmax())

# Payment method analysis

print("\nPayment Method Analysis:")
print(df.groupby("Payment_Method")["Amount"].sum())

import matplotlib.pyplot as plt

# Category wise expense chart
category_expenses.plot(
    kind="bar",
    title="Category Wise Expenses"
)

plt.xlabel("Category")
plt.ylabel("Amount (Rs)")
plt.tight_layout()
plt.show()

# Payment method pie chart
df.groupby("Payment_Method")["Amount"].sum().plot(
    kind="pie",
    autopct="%1.1f%%",
    title="Payment Method Distribution"
)

plt.ylabel("")
plt.show()
