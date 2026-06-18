import streamlit as st

st.set_page_config(page_title="Customer Churn Prediction")

st.title("📊 Customer Churn Prediction System")

st.write("Predict whether a customer is likely to leave the telecom service.")

gender = st.selectbox("Gender", ["Male", "Female"])

tenure = st.slider(
    "Tenure (Months)",
    min_value=0,
    max_value=72,
    value=12
)

monthly = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    value=50.0
)

if st.button("Predict Churn"):

    if tenure < 12 and monthly > 80:
        st.error("⚠ Customer Likely To Churn")
    else:
        st.success("✅ Customer Likely To Stay")