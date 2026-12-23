
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# Load dataset
df = pd.read_csv("data/transactions.csv")

# Clean existing data
df = df.dropna(subset=["Description", "Category"])

df["Description"] = df["Description"].astype(str).str.strip()
df["Category"] = df["Category"].astype(str).str.strip().str.title()

# Additional training examples
training_examples = pd.DataFrame({
    "Description": [
        "Uber Ride",
        "Ola Cab",
        "Rapido Bike",
        "Bus Ticket",
        "Metro Ticket",
        "Petrol",
        "Swiggy Food",
        "Zomato Order",
        "Pizza",
        "Restaurant Dinner",
        "Grocery Shopping",
        "Vegetables",
        "Milk",
        "Supermarket",
        "Amazon Shopping",
        "Flipkart Order",
        "Clothes Shopping",
        "Shoes",
        "Doctor Consultation",
        "Medicines",
        "Hospital Bill",
        "Movie Tickets",
        "Netflix Subscription",
        "Electricity Bill",
        "Mobile Recharge",
        "Internet Bill"
    ],

    "Category": [
        "Transport",
        "Transport",
        "Transport",
        "Transport",
        "Transport",
        "Transport",
        "Food",
        "Food",
        "Food",
        "Food",
        "Groceries",
        "Groceries",
        "Groceries",
        "Groceries",
        "Shopping",
        "Shopping",
        "Shopping",
        "Shopping",
        "Healthcare",
        "Healthcare",
        "Healthcare",
        "Entertainment",
        "Entertainment",
        "Utilities",
        "Utilities",
        "Utilities"
    ]
})

# Combine real data and additional examples
training_data = pd.concat(
    [df[["Description", "Category"]], training_examples],
    ignore_index=True
)

# ML Pipeline
ml_model = Pipeline([
    ("tfidf", TfidfVectorizer(ngram_range=(1, 2))),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
ml_model.fit(
    training_data["Description"],
    training_data["Category"]
)


# Hybrid AI + ML prediction
class ExpensePredictor:

    def predict(self, descriptions):

        results = []

        for description in descriptions:

            text = str(description).lower()

            if "uber eats" in text or "swiggy" in text or "zomato" in text:
                category = "Food"

            elif any(word in text for word in [
                "uber", "ola", "rapido", "cab",
                "taxi", "metro", "bus",
                "train", "petrol", "fuel"
            ]):
                category = "Transport"

            else:
                category = ml_model.predict([description])[0]

            results.append(category)

        return results


model = ExpensePredictor()


# Test Prediction
test_expense = [
    "Uber Ride",
    "Swiggy Food",
    "Grocery Shopping"
]

prediction = model.predict(test_expense)

for expense, category in zip(test_expense, prediction):
    print("Expense:", expense)
    print("Predicted Category:", category)
    print("---------------------")
