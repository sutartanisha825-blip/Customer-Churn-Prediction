import streamlit as st

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="centered"
)

st.title("Customer Churn Prediction")

st.write(
    "This application predicts whether a telecom customer "
    "is likely to leave the company."
)
import joblib

model = joblib.load("customer_churn_model.pkl")
preprocessor = joblib.load("customer_churn_preprocessor.pkl")
threshold = joblib.load("customer_churn_threshold.pkl")

st.success("Machine Learning model loaded successfully!")
