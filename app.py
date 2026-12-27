
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
import requests
from src.expense_categorizer import model
API_URL = "http://127.0.0.1:8000"
# Page Configuration
st.set_page_config(
    page_title="AI Personal Finance Manager",
    page_icon="💰",
    layout="wide"
)

FILE_PATH = "data/transactions.csv"

CATEGORIES = [
    "Food",
    "Transport",
    "Shopping",
    "Groceries",
    "Healthcare",
    "Entertainment",
    "Utilities",
    "Other"
]

# Create CSV if it does not exist
os.makedirs("data", exist_ok=True)

if not os.path.exists(FILE_PATH):
    pd.DataFrame(columns=[
        "Date",
        "Description",
        "Amount",
        "Category",
        "Payment_Method"
    ]).to_csv(FILE_PATH, index=False)

# Load Data

# Load Data from FastAPI

# ============== HOME PAGE ==============

if "page" not in st.session_state:
    st.session_state.page = "Home"

if st.session_state.page == "Home":

    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #101020, #202044);
    }
    .hero {
        text-align: center;
        padding: 80px 20px;
    }
    .hero h1 {
        font-size: 55px;
        color: white;
    }
    .hero p {
        font-size: 20px;
        color: #c4c4d8;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="hero">
        <h1>💰 AI FINANCE</h1>
        <h2 style="color:#a78bfa;">
        Smart Personal Finance Management
        </h2>
        <p>
        Manage Expenses, Track Budget and Save Money
        with Artificial Intelligence.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("### ✨ Explore Our Features")

    col1, col2 = st.columns(2)

    with col1:
        st.info("💳 Expense Tracking")
        st.info("🤖 AI Finance Chatbot")

    with col2:
        st.info("📊 Spending Analysis")
        st.info("🎯 Budget Management")

    st.write("")

    if st.button("🚀 GET STARTED", use_container_width=True):
        st.session_state.page = "Dashboard"
        st.rerun()

    st.stop()

# ============== END HOME PAGE ==============

try:
    response = requests.get(
        f"{API_URL}/expenses",
        timeout=5
    )

    response.raise_for_status()

    expenses = response.json()

    df = pd.DataFrame(expenses)

except requests.exceptions.RequestException as e:

    st.error(f"FastAPI Connection Error: {e}")

    df = pd.DataFrame(columns=[
        "Date",
        "Description",
        "Amount",
        "Category",
        "Payment_Method"
    ])

if df.empty:
    df = pd.DataFrame(columns=[
        "Date",
        "Description",
        "Amount",
        "Category",
        "Payment_Method"
    ])
st.write("DEBUG - Total Rows:", len(df))
st.dataframe(df)


df["Amount"] = pd.to_numeric(
    df["Amount"], errors="coerce"
).fillna(0)

df["Date"] = pd.to_datetime(
    df["Date"], errors="coerce"
)

# Main Dashboard

# Main Dashboard

# Main Dashboard

# HOME BUTTON - TOP POSITION
if st.button("🏠 Back to Home"):
    st.session_state.page = "Home"
    st.rerun()

st.title("💰 AI Expense & Personal Finance Management")
st.write("Manage your expenses and track your budget using AI.")

st.divider()

if st.button("🏠 Home"):
    st.session_state.page = "Home"
    st.rerun()


st.title("💰 AI Expense & Personal Finance Management")
st.write("Manage your expenses and track your budget using AI.")


st.divider()

# AI Expense Prediction
st.subheader("🤖 AI Expense Category Prediction")

description = st.text_input(
    "Enter Expense Description",
    key="expense_description"
)

predicted_category = None

if description.strip():
    # HOME BUTTON

  if st.button("🏠 Back to Home"):
    st.session_state.page = "Home"
    st.rerun()
    try:
        prediction = str(model.predict([description])[0]).strip()

        predicted_category = next(
            (
                cat for cat in CATEGORIES
                if cat.lower() == prediction.lower()
            ),
            None
        )

        if predicted_category:
            st.success(
                f"🤖 AI Suggested Category: {predicted_category}"
            )
            st.caption(
                "AI suggestion will be selected automatically. "
                "You can change it."
            )
        else:
            st.info(
                f"AI Prediction: {prediction}. "
                "Please select a category manually."
            )

    except Exception as e:
        st.warning(f"AI prediction unavailable: {e}")


# Add New Expense
st.header("➕ Add New Expense")

default_index = (
    CATEGORIES.index(predicted_category)
    if predicted_category in CATEGORIES
    else 0
)

with st.form("expense_form"):

    expense_date = st.date_input("Expense Date")
    description = st.text_input("Expense Description")

    amount = st.number_input(
        "Expense Amount (₹)",
        min_value=1.0,
        step=100.0
    )

    category = st.selectbox(
        "Select Category",
        CATEGORIES,
        index=default_index,
        key=f"category_{predicted_category or 'default'}"
    )

    payment_method = st.selectbox(
        "Payment Method",
        ["UPI", "Cash", "Card"]
    )

    submit = st.form_submit_button("Add Expense")


if submit:

    if not description.strip():

        st.warning("Please enter expense description.")

    else:

        expense_data = {
            "expense_date": str(expense_date),
            "description": description,
            "amount": amount,
            "category": category,
            "payment_method": payment_method
        }

        try:

            response = requests.post(
                f"{API_URL}/expenses",
                json=expense_data,
                timeout=5
            )

            response.raise_for_status()

            st.success("✅ Expense Added Successfully through FastAPI!")

            st.rerun()

        except requests.exceptions.RequestException as e:

            st.error(f"API Error: {e}")



# Prepare Data
df["Date"] = pd.to_datetime(
    df["Date"], errors="coerce"
)

df["Amount"] = pd.to_numeric(
    df["Amount"], errors="coerce"
).fillna(0)


# Monthly Budget
st.sidebar.header("💰 Monthly Budget")

budget = st.sidebar.number_input(
    "Enter Monthly Budget (₹)",
    min_value=0.0,
    value=15000.0,
    step=500.0
)

# Current Month Expenses
current_month = pd.Timestamp.today().to_period("M")

monthly_df = df[
    df["Date"].dt.to_period("M") == current_month
]

monthly_expenses = monthly_df["Amount"].sum()

remaining = budget - monthly_expenses


# Budget Status
st.subheader("📌 Budget Status")

if remaining < 0:
    st.error("⚠️ Budget Exceeded! You spent more than your budget.")

elif remaining <= budget * 0.20:
    st.warning("⚠️ Warning! Your monthly budget is almost finished.")

else:
    st.success("✅ You are within your monthly budget!")


# Dashboard Metrics
col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Expenses (This Month)",
    f"₹{monthly_expenses:,.2f}"
)

col2.metric(
    "Monthly Budget",
    f"₹{budget:,.2f}"
)

col3.metric(
    "Remaining Balance",
    f"₹{remaining:,.2f}"
)

st.divider()


# Category Wise Expenses
st.subheader("📊 Category Wise Expenses")

if not df.empty:

    category_data = df.groupby("Category")["Amount"].sum()

    fig, ax = plt.subplots()

    category_data.plot(
        kind="bar",
        ax=ax
    )

    ax.set_xlabel("Category")
    ax.set_ylabel("Amount (₹)")
    ax.set_title("Category Wise Spending")

    st.pyplot(fig)
    plt.close(fig)

else:
    st.info("No expense data available yet.")


# Payment Method Distribution

st.subheader("💳 Payment Method Distribution")

if not df.empty:

    payment_data = df.groupby("Payment_Method")["Amount"].sum()

    fig2, ax2 = plt.subplots(figsize=(5, 3.5))

    payment_data.plot(
        kind="pie",
        autopct="%1.1f%%",
        ax=ax2,
        radius=0.8,
        textprops={"fontsize": 10}
    )

    ax2.set_ylabel("")
    ax2.set_title("Payment Method Distribution", fontsize=13)

    plt.tight_layout()

    st.pyplot(fig2, use_container_width=False)

    plt.close(fig2)

else:
    st.info("No payment data available yet.")


# AI-Based Unusual Expense Detection

st.header("🚨 AI Anomaly Detection")

if not df.empty:

    anomaly_records = []
    eligible_categories = 0

    for category, group in df.groupby("Category"):

        amounts = group["Amount"]

        if len(amounts) < 4:
            continue

        eligible_categories += 1

        q1 = amounts.quantile(0.25)
        q3 = amounts.quantile(0.75)

        iqr = q3 - q1

        threshold = max(
            q3 + (1.5 * iqr),
            amounts.median() * 2
        )

        unusual = group[
            group["Amount"] > threshold
        ].copy()

        if not unusual.empty:

            unusual["Detection_Threshold"] = round(threshold, 2)

            unusual["Detection_Reason"] = (
                "Amount is higher than the category's normal spending range"
            )

            anomaly_records.append(
                unusual[
                    [
                        "Date",
                        "Description",
                        "Category",
                        "Amount",
                        "Detection_Threshold",
                        "Detection_Reason"
                    ]
                ]
            )

    if anomaly_records:

        result = pd.concat(
            anomaly_records,
            ignore_index=True
        )

        st.warning("⚠️ Unusual expenses detected!")

        st.dataframe(
            result,
            use_container_width=True
        )

        st.info(
            "The system compares each expense with the normal "
            "spending range of its category."
        )

    elif eligible_categories > 0:

        st.success("✅ No unusual expenses detected!")

    else:

        st.info(
            "Add at least 4 expenses in the same category "
            "to detect unusual spending."
        )

else:
    st.info("No expense data available.")


# Expense History
st.header("📋 Expense History")

if not df.empty:
    st.dataframe(
        df.sort_values("Date", ascending=False),
        use_container_width=True
    )
else:
    st.info("No expenses added yet.")


# Expense Analytics
st.header("📈 Expense Analytics")

if not df.empty:

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Transactions",
            len(df)
        )

    with col2:
        st.metric(
            "Total Spending",
            f"₹{df['Amount'].sum():,.2f}"
        )


# Monthly Expense Analysis

# Monthly Expense Analysis
st.header("📅 Monthly Expense Analysis")

if not df.empty:

    monthly_df_all = df.dropna(subset=["Date"]).copy()

    monthly_df_all["Month"] = (
        monthly_df_all["Date"].dt.strftime("%Y-%m")
    )

    # Calculate monthly spending
    monthly_data = (
        monthly_df_all.groupby("Month")["Amount"]
        .sum()
        .sort_index()
    )

    if not monthly_data.empty:


        
        st.subheader("Monthly Spending Chart")

        import matplotlib.pyplot as plt

        monthly_data = monthly_data.sort_index()

        fig, ax = plt.subplots(figsize=(10, 5))

        # Fixed chart size and scale
        fig.set_size_inches(10, 5)

        months = monthly_data.index.tolist()
        amounts = monthly_data.values

        ax.bar(
            range(len(months)),
            amounts,
            width=0.5
        )

        # Fixed Y-axis
        ax.set_ylim(0, 40000)
        ax.set_yticks(range(0, 40001, 5000))

        ax.set_xticks(range(len(months)))
        ax.set_xticklabels(months, rotation=45)

        ax.set_xlabel("Month")
        ax.set_ylabel("Expenses (₹)")
        ax.set_title("Monthly Spending Analysis")

        ax.grid(axis="y", alpha=0.3)
        ax.set_axisbelow(True)

        plt.tight_layout()

        st.pyplot(fig, use_container_width=False)
        plt.close(fig)


        # Highest spending month
        highest_month = monthly_data.idxmax()

        st.subheader("🏆 Highest Spending Month")

        st.success(
            pd.to_datetime(highest_month).strftime("%B %Y")
        )

    else:
        st.info("No monthly expense data available.")

else:
    st.info("Please add expenses first.")

st.divider()



# Smart Financial Insights

st.header("💡 AI Financial Insights")

if not monthly_df.empty:

    category_spending = (
        monthly_df.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    highest_category = category_spending.idxmax()
    highest_amount = category_spending.max()

    st.info(
        f"Your highest spending category this month is "
        f"{highest_category}: ₹{highest_amount:,.2f}"
    )

    budget_used = (
        (monthly_expenses / budget) * 100
        if budget > 0 else 0
    )

    st.metric(
        "Budget Used",
        f"{budget_used:.1f}%"
    )

    if budget > 0 and budget_used >= 100:

        st.warning(
            "Your budget has been exceeded. "
            "Review your expenses and plan your next spending."
        )

    elif budget > 0 and budget_used >= 80:

        st.warning(
            "You have used most of your monthly budget. "
            "Try to reduce non-essential expenses."
        )

    else:

        st.success(
            "Your spending is within your current budget."
        )

    st.subheader("💰 Money Saving Suggestion")

    st.write(
        f"Review your expenses in {highest_category}. "
        "Consider setting a spending limit for this category."
    )

else:

    st.info("Add monthly expenses to generate financial insights.")

# AI Spending Analysis

st.header("🧠 AI Spending Analysis")

if not df.empty:

    category_spending = (
        df.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    highest_category = category_spending.idxmax()
    highest_amount = category_spending.max()

    st.subheader("🏆 Highest Spending Category")

    st.success(
        f"{highest_category}: ₹{highest_amount:,.2f}"
    )

    
    st.subheader("📊 Category Spending Details")

    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(10, 5))

    categories = category_spending.index.tolist()
    amounts = category_spending.values

    ax.bar(categories, amounts, width=0.6)

    # Fixed Y-axis
    ax.set_ylim(0, 10000)
    ax.set_yticks(range(0, 10001, 1000))

    ax.set_xlabel("Category")
    ax.set_ylabel("Expenses (₹)")
    ax.set_title("Category Spending Details")

    plt.xticks(rotation=45)
    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)

    plt.tight_layout()

    st.pyplot(fig, use_container_width=False)
    plt.close(fig)


    st.subheader("💡 AI Suggestions")

    if highest_amount > 0:

        st.write(
            f"You are spending the most on {highest_category}."
        )

        st.write(
            f"Total spending in this category is ₹{highest_amount:,.2f}."
        )

        st.info(
            f"Suggestion: Try to control your "
            f"{highest_category} expenses."
        )

else:

    st.info("Add expenses to see spending analysis.")
# Monthly Spending Analysis


# Monthly Spending Analysis


# Monthly Spending Analysis

st.subheader("📅 Monthly Spending Analysis")

analysis_df = df.dropna(subset=["Date"]).copy()

if not analysis_df.empty:

    analysis_df["Month"] = analysis_df["Date"].dt.to_period("M")

    monthly_data = (
        analysis_df.groupby("Month")["Amount"]
        .sum()
        .sort_index()
    )

    # Monthly Bar Chart
    fig, ax = plt.subplots(figsize=(12, 5))

    ax.bar(
        monthly_data.index.astype(str),
        monthly_data.values,
        width=0.55
    )

    ax.set_title("Monthly Spending Analysis")
    ax.set_xlabel("Month")
    ax.set_ylabel("Expenses (₹)")

    ax.set_ylim(0, 15000)

    ax.grid(axis="y", alpha=0.3)
    ax.set_axisbelow(True)

    plt.xticks(rotation=45)
    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)

    # Highest Spending Month
    highest_month = monthly_data.idxmax()
    highest_amount = monthly_data.max()

    st.subheader("🏆 Highest Spending Month")

    st.success(
        f"{highest_month.strftime('%B %Y')}: ₹{highest_amount:,.2f}"
    )

else:
    st.info("No monthly expense data available.")



# Budget vs Actual Spending

st.subheader("💰 Budget vs Actual Spending")

actual_spending = monthly_df["Amount"].sum()
remaining_budget = budget - actual_spending

col1, col2, col3 = st.columns(3)

col1.metric("Monthly Budget", f"₹{budget:,.2f}")
col2.metric("Actual Spending", f"₹{actual_spending:,.2f}")
col3.metric("Remaining Budget", f"₹{remaining_budget:,.2f}")

if remaining_budget < 0:
    st.error("⚠️ Monthly Budget Exceeded!")
else:
    st.success("✅ You are within your monthly budget!")


# AI Expense Prediction


st.subheader("🤖 AI Expense Prediction")

if not df.empty:

    from sklearn.linear_model import LinearRegression

    prediction_df = df.dropna(subset=["Date"]).copy()

    prediction_df["Month"] = (
        prediction_df["Date"].dt.to_period("M")
    )

    prediction_data = (
        prediction_df.groupby("Month")["Amount"]
        .sum()
        .sort_index()
    )

    if len(prediction_data) >= 2:

        X = list(range(len(prediction_data)))
        y = prediction_data.values

        regression_model = LinearRegression()

        regression_model.fit(
            [[value] for value in X],
            y
        )

        prediction = regression_model.predict(
            [[len(prediction_data)]]
        )[0]

        # If prediction is negative, use recent average
        if prediction <= 0:
            prediction = prediction_data.tail(3).mean()

            st.info(
                "Recent monthly average is used because "
                "the regression prediction was negative."
            )

        next_month = prediction_data.index[-1] + 1

        st.metric(
            f"Estimated {next_month.strftime('%B %Y')} Expense",
            f"₹{prediction:,.2f}"
        )

        st.info(
            "This is an estimated expense based on your previous spending data."
        )

    else:
        st.info(
            "Prediction ke liye kam se kam 2 different months ka data chahiye."
        )

else:
    st.info("Add expenses to generate an AI prediction.")

# AI Finance Chatbot

st.divider()

st.header("🤖 AI Finance Chatbot")

st.write(
    "Ask me anything about your expenses, budget and savings!"
)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display previous messages
for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
# Chat input
user_question = st.chat_input(
    "Ask about your expenses..."
)


if user_question:

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.write(user_question)


    # Yahan total, monthly, budget,
    # category, saving aur warning wala code aayega

    
    question = user_question.lower()

    if "highest" in question or "category" in question:

        if not df.empty:
            category_data = df.groupby("Category")["Amount"].sum()
            highest = category_data.idxmax()

            answer = (
                f"Your highest spending category is {highest}, "
                f"with ₹{category_data.max():,.2f}."
            )
        else:
            answer = "No expense data available."

    elif "over budget" in question or "warning" in question:

        if remaining < 0:
            answer = (
                f"Warning! You exceeded your budget by "
                f"₹{abs(remaining):,.2f}."
            )
        else:
            answer = (
                f"You are within your budget. "
                f"Remaining balance: ₹{remaining:,.2f}."
            )
    
    elif "predict" in question or "prediction" in question or "forecast" in question or "next month" in question:

        if not df.empty and "Date" in df.columns:
            prediction_df = df.copy()
            prediction_df["Date"] = pd.to_datetime(
                prediction_df["Date"], errors="coerce"
            )
            prediction_df["Amount"] = pd.to_numeric(
                prediction_df["Amount"], errors="coerce"
            )
            prediction_df = prediction_df.dropna(
                subset=["Date", "Amount"]
            )

            if not prediction_df.empty:
                prediction_df["Month"] = (
                    prediction_df["Date"].dt.to_period("M")
                )

                monthly_totals = prediction_df.groupby("Month")["Amount"].sum()

                current_month = pd.Timestamp.today().to_period("M")
                completed_months = monthly_totals[
                    monthly_totals.index < current_month
                ]

                if completed_months.empty:
                    completed_months = monthly_totals

                predicted_expense = completed_months.tail(3).mean()
                next_month = pd.Timestamp.today() + pd.offsets.MonthBegin(1)

                answer = (
                    f"Your estimated expenses for {next_month.strftime('%B %Y')} "
                    f"are ₹{predicted_expense:,.2f}. "
                    f"This estimate is based on your recent monthly spending."
                )
            else:
                answer = "Not enough valid expense data for prediction."
        else:
            answer = "No expense data available for prediction."
        

    elif "monthly" in question:

        answer = (
            f"Your expenses this month are "
            f"₹{monthly_expenses:,.2f}."
        )

    elif "total" in question or "spending" in question:

        answer = (
            f"Your total recorded expenses are "
            f"₹{df['Amount'].sum():,.2f}."
        )

    elif "budget" in question or "remaining" in question:

        answer = (
            f"Your monthly budget is ₹{budget:,.2f}. "
            f"Your remaining balance is ₹{remaining:,.2f}."
        )

    elif "saving" in question or "save money" in question:

        if not df.empty:
            category_data = df.groupby("Category")["Amount"].sum()
            highest = category_data.idxmax()

            answer = (
                f"Your highest expense is in {highest}. "
                f"Try reducing unnecessary spending in this category."
            )
        else:
            answer = "Add expenses first to get savings suggestions."
    

    elif any(word in question for word in [
        "lunch", "breakfast", "dinner",
        "uber", "shopping", "transport", "food"
    ]):

        if not df.empty and "Description" in df.columns:

            search_term = next(
                word for word in [
                    "lunch", "breakfast", "dinner",
                    "uber", "shopping", "transport", "food"
                ]
                if word in question
            )

            expense_df = df[
                df["Description"].astype(str).str.contains(
                    search_term, case=False, na=False
                )
            ]

            if not expense_df.empty:
                total = expense_df["Amount"].sum()

                answer = (
                    f"Your total {search_term} spending is "
                    f"₹{total:,.2f}."
                )
            else:
                answer = f"No {search_term} expenses found."

        else:
            answer = "No expense data available."

    else:
        answer = (
            "I can help with total spending, monthly expenses, "
            "budget, highest category, lunch, Uber and savings."
        )

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.write(answer)




