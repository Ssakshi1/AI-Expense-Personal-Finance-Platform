import pandas as pd
from sklearn.linear_model import LinearRegression

# Load sample data
df = pd.read_csv("data/sample_transactions.csv")

# Convert date into month
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month

# Calculate monthly expenses
monthly_expenses = df.groupby("Month")["Amount"].sum()

# Prepare data for ML
X = monthly_expenses.index.values.reshape(-1, 1)
y = monthly_expenses.values

# Train Linear Regression model
model = LinearRegression()
model.fit(X, y)

# Predict next month expense
next_month = [[5]]
prediction = model.predict(next_month)

print("Monthly Expenses:")
print(monthly_expenses)

print("\nPredicted May 2027 Expense:")
print(f"₹{prediction[0]:,.2f}")