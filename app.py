import streamlit as st
import joblib
import pandas as pd

model = joblib.load("fraud_detection.pkl") 

st.title("Online Payment Fraud Detection")

st.write("Our First Streamlit App")

st.header("Transaction Details")

amount = st.number_input("Transaction Amount", min_value=0.0, max_value=1000.0)
hour = st.number_input("Transaction Hour", min_value=0, max_value=23)
transaction_type = st.selectbox(
    "Transaction Type", ["Payment", "Withdrawal", "Transfer", "Purchase"]
)
account_age = st.number_input("Account Age (Days)", min_value=0, max_value=365)
transactions_24h = st.number_input("Transaction in Last 24 hours", min_value=0)
avg_amount = st.number_input("Average Transaction amount", min_value=0.0)
device = st.selectbox(
    "Device Type", ["Mobile", "Desktop", "Tablet"]
)
location = st.selectbox(
    "Location Type", ["Home", "Office", "Public", "Unknown"]
)
international = st.selectbox(
    "International Transaction", ["Yes", "No"]
)
failed_count = st.number_input("Failed Transaction count", min_value=0)

if st.button("Check Transaction"):
    transaction = {
        "Transaction_Amount": amount,
        "Transaction_Hour": hour,
        "Transaction_Type": transaction_type,
        "Account_Age_Days": account_age,
        "Transactions_Last_24H": transactions_24h,
        "Avg_Transaction_Amount": avg_amount,
        "Device_Type": device,
        "Location_Type": location,
        "International_Transaction": international,
        "Failed_Transaction_Count": failed_count
    }
    input_df = pd.DataFrame([transaction])

    prediction = model.predict(input_df)[0]

    if prediction == 1:
        st.error("Fraud Detection")
    else:
        st.success("Legitimate Transaction")