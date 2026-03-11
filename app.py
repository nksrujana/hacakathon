import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

st.title("Uber Fare Prediction")

pickup_lat = st.number_input("Pickup Latitude")
pickup_lon = st.number_input("Pickup Longitude")
drop_lat = st.number_input("Dropoff Latitude")
drop_lon = st.number_input("Dropoff Longitude")
passengers = st.number_input("Passenger Count")

# Simple distance calculation
distance = np.sqrt((pickup_lat-drop_lat)**2 + (pickup_lon-drop_lon)**2)

if st.button("Predict Fare"):
    
    features = np.array([[pickup_lat,pickup_lon,drop_lat,drop_lon,passengers,distance]])
    
    prediction = model.predict(features)
    
    st.success(f"Estimated Fare: ${prediction[0]:.2f}")