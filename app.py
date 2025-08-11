import streamlit as st
import numpy as np
import joblib

# Load the trained model
model = joblib.load("model.pkl")

st.title("Mine vs Rock Prediction App")
st.write("Enter the 60 SONAR features separated by commas:")

# Single-line input for all features
features_input = st.text_input("Features (comma-separated)", "")

if st.button("Predict"):
    try:
        # Convert string to list of floats
        features = [float(x.strip()) for x in features_input.split(",")]
        
        if len(features) != 60:
            st.error("Please enter exactly 60 values.")
        else:
            input_data = np.array([features])
            prediction = model.predict(input_data)[0]

            if prediction == "R":
                st.success("Prediction: 🚢 Rock")
            else:
                st.success("Prediction: 💣 Mine")
    except ValueError:
        st.error("Please enter valid numeric values separated by commas.")
