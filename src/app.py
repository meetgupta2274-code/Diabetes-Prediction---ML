import streamlit as st
import numpy as np
import pickle

# Load trained model and scaler
model = pickle.load(open("models/diabetes_model.pkl","rb"))
scaler = pickle.load(open("models/scaler.pkl","rb"))

st.set_page_config(page_title="Diabetes Prediction", page_icon="🩺")

st.title("🩺 Diabetes Prediction System")

pregnancies = st.number_input("Pregnancies")
glucose = st.number_input("Glucose Level")
blood_pressure = st.number_input("Blood Pressure")
skin_thickness = st.number_input("Skin Thickness")
insulin = st.number_input("Insulin")
bmi = st.number_input("BMI")
diabetes_pedigree = st.number_input("Diabetes Pedigree Function")
age = st.number_input("Age")

input_data = (
    pregnancies,
    glucose,
    blood_pressure,
    skin_thickness,
    insulin,
    bmi,
    diabetes_pedigree,
    age
)

if st.button("Predict"):

    input_array = np.asarray(input_data).reshape(1,-1)

    std_data = scaler.transform(input_array)

    prediction = model.predict(std_data)

    if prediction[0] == 0:
        st.success("Person is NOT Diabetic")
    else:
        st.error("Person is Diabetic")