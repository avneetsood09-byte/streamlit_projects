import streamlit as st

# App title
st.title("🏦 Loan Approval Prediction App")
st.write("Enter applicant details to check loan eligibility.")

# User inputs
name = st.text_input("Applicant Name")

age = st.number_input("Age", min_value=18, max_value=70, value=25)

income = st.number_input(
    "Monthly Income (₹)",
    min_value=0,
    value=30000
)

credit_score = st.slider(
    "Credit Score",
    min_value=300,
    max_value=900,
    value=650
)

loan_amount = st.number_input(
    "Loan Amount Required (₹)",
    min_value=0,
    value=100000
)

employment = st.selectbox(
    "Employment Type",
    ["Salaried", "Self-Employed", "Unemployed"]
)

# Button
if st.button("Check Loan Approval"):

    # Simple rule-based decision
    if (credit_score >= 650 and
        income >= 25000 and
        loan_amount <= income * 20 and
        employment != "Unemployed"):

        st.success("Congratulations! Loan Approved 🎉")
        st.write("Applicant:", name)
        st.write("Loan Amount: ₹", loan_amount)

    else:
        st.error("Sorry! Loan Not Approved ❌")
        st.write("Please improve your eligibility.")










