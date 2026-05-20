import streamlit as st
import requests

# Page config
st.set_page_config(
    page_title="Finance Stock Prediction",
    layout="centered"
)

# Title
st.title("📈 Finance Stock Prediction App")

st.write(
    "Enter stock values to predict market movement"
)

# User Inputs
open_price = st.number_input(
    "Open Price",
    min_value=0.0,
    value=100.0
)

high_price = st.number_input(
    "High Price",
    min_value=0.0,
    value=105.0
)

low_price = st.number_input(
    "Low Price",
    min_value=0.0,
    value=95.0
)

volume = st.number_input(
    "Volume",
    min_value=0.0,
    value=10000.0
)

# Predict button
if st.button("Predict"):

    # Create payload
    payload = {
        "open": open_price,
        "high": high_price,
        "low": low_price,
        "volume": volume
    }

    try:

        # Send request
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=payload
        )

        # Get prediction
        result = response.json()

        # Show result
        st.success(
            f"Prediction: {result['prediction']}"
        )

    except Exception as e:

        st.error(
            f"Error connecting to backend: {e}"
        )