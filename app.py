import os
import pickle
import joblib
import numpy as np
import streamlit as st

st.set_page_config(page_title="Heart Disease Prediction (KNN)", page_icon="❤️")

# Build the exact path relative to app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "heart_knn_model.pkl")

@st.cache_resource
def load_model(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Model file not found at: {path}")
    try:
        return joblib.load(path)
    except Exception:
        with open(path, "rb") as f:
            return pickle.load(f)

st.title("❤️ Heart Disease Prediction App")
st.write("Enter the patient details below to predict the risk of heart disease using the KNN model.")

try:
    model = load_model(MODEL_PATH)
except Exception as e:
    st.error(f"Could not load model file: {e}")
    st.stop()

# Standard 13 heart disease input features
col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", min_value=1, max_value=120, value=45)
    sex = st.selectbox("Sex", options=[1, 0], format_func=lambda x: "Male (1)" if x == 1 else "Female (0)")
    cp = st.selectbox("Chest Pain Type (cp)", options=[0, 1, 2, 3])
    trestbps = st.number_input("Resting Blood Pressure (trestbps)", min_value=50, max_value=250, value=120)
    chol = st.number_input("Serum Cholesterol (chol)", min_value=100, max_value=600, value=200)
    fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl (fbs)", options=[0, 1])
    restecg = st.selectbox("Resting ECG Results (restecg)", options=[0, 1, 2])

with col2:
    thalach = st.number_input("Max Heart Rate Achieved (thalach)", min_value=50, max_value=250, value=150)
    exang = st.selectbox("Exercise Induced Angina (exang)", options=[0, 1])
    oldpeak = st.number_input("ST Depression (oldpeak)", min_value=0.0, max_value=10.0, value=1.0, step=0.1)
    slope = st.selectbox("Slope of Peak Exercise ST Segment (slope)", options=[0, 1, 2])
    ca = st.selectbox("Number of Major Vessels (ca)", options=[0, 1, 2, 3, 4])
    thal = st.selectbox("Thalassemia (thal)", options=[0, 1, 2, 3])

if st.button("Predict"):
    features = np.array([[age, sex, cp, trestbps, chol, fbs, restecg,
                          thalach, exang, oldpeak, slope, ca, thal]])
    try:
        prediction = model.predict(features)[0]
        if prediction == 1:
            st.error("Result: Higher risk of Heart Disease detected (1).")
        else:
            st.success("Result: Low risk of Heart Disease detected (0).")
    except Exception as e:
        st.error(f"Prediction error: {e}")