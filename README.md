# Uber Fare Prediction using Linear Regression 🚕

## Project Overview
This project predicts the fare amount of Uber rides using machine learning. The model estimates the taxi fare based on trip information such as pickup location, drop-off location, passenger count, and travel distance.

The project demonstrates how regression algorithms can be used to solve real-world price prediction problems.

---

## Problem Statement
Predict the Uber taxi fare price based on trip details.

Input features:
- Pickup latitude
- Pickup longitude
- Dropoff latitude
- Dropoff longitude
- Passenger count
- Distance between pickup and drop locations

Output:
- Predicted Uber fare amount

---

## Dataset
Dataset used in this project:

Uber Fares Dataset from Kaggle

The dataset contains historical Uber ride data including geographic coordinates and fare amounts.

---

## Feature Engineering
To improve model performance, the distance between pickup and drop locations was calculated using geographic coordinates.

A new feature called **distance_km** was created using the Haversine distance formula.

---

## Machine Learning Model
The model used in this project is:

Linear Regression

Linear Regression is a supervised learning algorithm used for predicting continuous values. It models the relationship between input variables and the target variable by fitting a linear equation.

---

## Model Evaluation
The model was evaluated using the following metrics:

MAE (Mean Absolute Error)  
RMSE (Root Mean Squared Error)

These metrics measure the difference between predicted fares and actual fares.

---

## Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit

---

## Running the Project

Install dependencies

pip install -r requirements.txt

Run the application

streamlit run app.py

---

## Project Structure

Uber-Fare-Prediction

app.py  
model.pkl  
requirements.txt  
uber_fare_prediction.ipynb  
README.md

---

## Conclusion
This project demonstrates how machine learning can be used to estimate Uber taxi fares based on trip details. Linear Regression provides a simple and interpretable baseline model for fare prediction.

Future improvements may include using more advanced algorithms such as Random Forest or XGBoost to improve prediction accuracy.