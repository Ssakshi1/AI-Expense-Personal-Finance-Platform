
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import date
from pathlib import Path
from typing import Literal
import csv

app = FastAPI(
    title="AI Personal Finance Management API",
    description="Backend for AI Finance Project",
    version="1.0"
)

FILE_PATH = (
    Path(__file__).resolve().parent
    / "data"
    / "transactions.csv"
)

COLUMNS = [
    "Date",
    "Description",
    "Amount",
    "Category",
    "Payment_Method"
]


class Expense(BaseModel):
    expense_date: date = Field(default_factory=date.today)
    description: str = Field(min_length=1)
    amount: float = Field(gt=0)

    category: Literal[
        "Food", "Transport", "Shopping", "Groceries",
        "Healthcare", "Entertainment", "Utilities", "Other"
    ]

    payment_method: Literal["UPI", "Cash", "Card"]


@app.get("/")
def home():
    return {"message": "AI Finance API is running successfully!"}


@app.get("/health")
def health():
    return {"status": "Healthy"}


@app.post("/expenses")
def add_expense(expense: Expense):

    FILE_PATH.parent.mkdir(parents=True, exist_ok=True)

    file_exists = FILE_PATH.exists() and FILE_PATH.stat().st_size > 0

    with open(FILE_PATH, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS)

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "Date": expense.expense_date.isoformat(),
            "Description": expense.description,
            "Amount": expense.amount,
            "Category": expense.category,
            "Payment_Method": expense.payment_method
        })

    return {"message": "Expense Added Successfully!"}


@app.get("/expenses")
def get_expenses():

    if not FILE_PATH.exists():
        return []

    with open(FILE_PATH, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)
