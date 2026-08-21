import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from utils import regressor, label_encoders

st.set_page_config(page_title="Maximum EMI Prediction", page_icon="💰")

st.title("💰 Maximum Monthly EMI Prediction")
st.markdown("Enter customer financial information to predict the maximum affordable EMI.")

# ------------------------
# Customer Details
# ------------------------

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 18, 70, 30)

    gender = st.selectbox(
        "Gender",
        label_encoders["gender"].classes_
    )

    marital = st.selectbox(
        "Marital Status",
        label_encoders["marital_status"].classes_
    )

    education = st.selectbox(
        "Education",
        label_encoders["education"].classes_
    )

    salary = st.number_input(
        "Monthly Salary",
        5000, 500000, 40000
    )

    employment = st.selectbox(
        "Employment Type",
        label_encoders["employment_type"].classes_
    )

with col2:
    years = st.number_input(
        "Years of Employment",
        0, 40, 5
    )

    company = st.selectbox(
        "Company Type",
        label_encoders["company_type"].classes_
    )

    house = st.selectbox(
        "House Type",
        label_encoders["house_type"].classes_
    )

    family = st.number_input(
        "Family Size",
        1, 10, 4
    )

    dependents = st.number_input(
        "Dependents",
        0, 8, 2
    )

# ------------------------
# Monthly Expenses
# ------------------------

st.subheader("Monthly Expenses")

c1, c2, c3 = st.columns(3)

with c1:
    rent = st.number_input("Rent", 0, 100000, 8000)
    school = st.number_input("School Fees", 0, 50000, 0)

with c2:
    college = st.number_input("College Fees", 0, 50000, 0)
    travel = st.number_input("Travel", 0, 30000, 3000)

with c3:
    grocery = st.number_input("Groceries", 0, 50000, 12000)
    other = st.number_input("Other Expenses", 0, 50000, 4000)

# ------------------------
# Financial Details
# ------------------------

st.subheader("Financial Information")

d1, d2, d3 = st.columns(3)

with d1:
    existing = st.selectbox(
        "Existing Loans",
        label_encoders["existing_loans"].classes_
    )

with d2:
    current_emi = st.number_input("Current EMI", 0, 100000, 0)

with d3:
    credit = st.number_input("Credit Score", 300, 850, 700)

bank = st.number_input("Bank Balance", 0, 5000000, 50000)
emergency = st.number_input("Emergency Fund", 0, 1000000, 20000)

scenario = st.selectbox(
    "EMI Scenario",
    label_encoders["emi_scenario"].classes_
)

requested_amount = st.number_input(
    "Requested Loan Amount",
    10000, 5000000, 300000
)

requested_tenure = st.selectbox(
    "Requested Tenure",
    [12, 24, 36, 48, 60, 84]
)

# ------------------------
# Feature Engineering
# ------------------------

total_expense = (
    rent + school + college +
    travel + grocery + other + current_emi
)

disposable = salary - total_expense

dti = current_emi / max(salary, 1)
expense_ratio = total_expense / max(salary, 1)
saving_ratio = emergency / max(salary, 1)
affordability = disposable / max(salary, 1)

# ------------------------
# Prediction
# ------------------------

if st.button("Predict Maximum EMI", use_container_width=True):

    input_df = pd.DataFrame([{
        "age": age,
        "gender": label_encoders["gender"].transform([gender])[0],
        "marital_status": label_encoders["marital_status"].transform([marital])[0],
        "education": label_encoders["education"].transform([education])[0],
        "monthly_salary": salary,
        "employment_type": label_encoders["employment_type"].transform([employment])[0],
        "years_of_employment": years,
        "company_type": label_encoders["company_type"].transform([company])[0],
        "house_type": label_encoders["house_type"].transform([house])[0],
        "monthly_rent": rent,
        "family_size": family,
        "dependents": dependents,
        "school_fees": school,
        "college_fees": college,
        "travel_expenses": travel,
        "groceries_utilities": grocery,
        "other_monthly_expenses": other,
        "existing_loans": label_encoders["existing_loans"].transform([existing])[0],
        "current_emi_amount": current_emi,
        "credit_score": credit,
        "bank_balance": bank,
        "emergency_fund": emergency,
        "emi_scenario": label_encoders["emi_scenario"].transform([scenario])[0],
        "requested_amount": requested_amount,
        "requested_tenure": requested_tenure,
        "total_monthly_expenses": total_expense,
        "disposable_income": disposable,
        "debt_to_income_ratio": round(dti,3),
        "expense_to_income_ratio": round(expense_ratio,3),
        "savings_ratio": round(saving_ratio,3),
        "affordability_ratio": round(affordability,3)
    }])

    prediction = regressor.predict(input_df)[0]

    st.success(f"Predicted Maximum EMI: ₹ {prediction:,.0f}")

    colA, colB, colC = st.columns(3)

    colA.metric("Disposable Income", f"₹ {disposable:,.0f}")
    colB.metric("DTI Ratio", f"{dti:.2f}")
    colC.metric("Affordability", f"{affordability:.2f}")