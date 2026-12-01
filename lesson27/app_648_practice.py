import pandas as pd
import streamlit as st

st.title("Telco Customer Churn")

# Load the data
df = pd.read_csv("lesson27/Telco_customer_churn.csv")

columns = [
    "CustomerID",
    "City",
    "Tenure Months",
    "Contract",
    "Internet Service",
    "Payment Method",
    "Monthly Charges",
    "Churn Value",
]

df = df[columns]

# A simple filter
contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])

filtered = df[df["Contract"] == contract]

st.write("Customers:", len(filtered))
st.write("Churn rate:", round(filtered["Churn Value"].mean(), 3))

# Show the dataframe
st.dataframe(filtered)

# Plot 1: churn rate by internet service
st.subheader("Churn rate by internet service")
churn_by_internet = filtered.groupby("Internet Service")["Churn Value"].mean()
st.bar_chart(churn_by_internet)

# Plot 2: churn rate by tenure
st.subheader("Churn rate by tenure")
churn_by_tenure = filtered.groupby("Tenure Months")["Churn Value"].mean()
st.line_chart(churn_by_tenure)
