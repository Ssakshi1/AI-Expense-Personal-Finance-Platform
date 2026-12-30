import pandas as pd

df = pd.read_csv("data/transactions.csv")

print("===== AI BUDGET TRACKER =====")

budget = float(input("Enter your monthly budget: "))

total_expenses = df["Amount"].sum()

remaining = budget - total_expenses

print("\nMonthly Budget:", budget)
print("Total Expenses:", total_expenses)
print("Remaining Balance:", remaining)

if remaining < 0:
    print("Warning! Budget Exceeded.")

else:
    print("You are within your budget.")