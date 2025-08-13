
import streamlit as st
import pickle
import pandas as pd

# Load model
model = pickle.load(open('calorie_model.pkl', 'rb'))

st.set_page_config(page_title="Calorie Burn Prediction", layout="centered")
st.title("🔥 Calorie Burn Prediction System")
st.write("Enter your details to estimate the calories burned.")

# User inputs
gender = st.selectbox("Gender", ["Male", "Female"])
age = st.number_input("Age", min_value=10, max_value=100, value=25)
height = st.number_input("Height (cm)", min_value=100, max_value=250, value=170)
weight = st.number_input("Weight (kg)", min_value=30, max_value=200, value=70)
duration = st.number_input("Activity Duration (minutes)", min_value=1, max_value=300, value=30)
activity = st.selectbox("Activity Type", ["Walking", "Running", "Cycling"])

# Convert gender
gender_num = 0 if gender == "Male" else 1

# Predict button
if st.button("Predict Calories Burned"):
    # Prepare input
    data = {'Gender': [gender_num], 'Age': [age], 'Height': [height], 'Weight': [weight], 'Duration': [duration], 'Activity': [activity]}
    df = pd.DataFrame(data)

    # One-hot encoding like training
    df = pd.get_dummies(df, columns=['Activity'], drop_first=True)

    # Align columns with model features
    expected_cols = model.feature_names_in_
    for col in expected_cols:
        if col not in df.columns:
            df[col] = 0
    df = df[expected_cols]

    # Prediction
    prediction = model.predict(df)[0]
    st.success(f"Estimated Calories Burned: {prediction:.2f} kcal")

    # Tips
    if prediction < 100:
        st.info("Low calorie burn — consider increasing intensity or duration.")
    elif prediction < 300:
        st.info("Moderate calorie burn — good for casual workouts.")
    else:
        st.info("High calorie burn — great job! Keep hydrated.")
