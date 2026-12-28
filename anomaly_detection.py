
import pandas as pd
from sklearn.ensemble import IsolationForest

# Load dataset
df = pd.read_csv("data/transactions.csv")

print("===== ANOMALY DETECTION =====")

# Select Amount column
X = df[["Amount"]]

# Create AI model
model = IsolationForest(
    contamination=0.1,
    random_state=42
)

# Train model
model.fit(X)

# Predict anomalies
df["Prediction"] = model.predict(X)

# Display results
for index, row in df.iterrows():

    if row["Prediction"] == -1:
        print(
            row["Date"],
            row["Description"],
            row["Amount"],
            "UNUSUAL EXPENSE"
        )

    else:
        print(
            row["Date"],
            row["Description"],
            row["Amount"],
            "Normal Expense"
        )

print("\nAnomaly Detection Completed!")
