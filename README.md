# Heart Disease Prediction App (KNN)

An interactive web application built with **Python**, **scikit-learn**, and **Streamlit** that predicts heart disease risk using a K-Nearest Neighbors (KNN) machine learning model.

## Features
- Clean, two-column Streamlit interface for entering patient health parameters
- Real-time prediction using a trained KNN model (`models/heart_knn_model.pkl`)
- Safe model loading with support for both `joblib` and `pickle` formats

## Input Features
The app accepts 13 standard clinical inputs:
1. Age (`age`)
2. Sex (`sex`)
3. Chest Pain Type (`cp`)
4. Resting Blood Pressure (`trestbps`)
5. Serum Cholesterol (`chol`)
6. Fasting Blood Sugar > 120 mg/dl (`fbs`)
7. Resting ECG Results (`restecg`)
8. Max Heart Rate Achieved (`thalach`)
9. Exercise Induced Angina (`exang`)
10. ST Depression (`oldpeak`)
11. Slope of Peak Exercise ST Segment (`slope`)
12. Number of Major Vessels (`ca`)
13. Thalassemia (`thal`)

## Project Structure
```text
heart-disease-prediction-knn/
├── app.py
├── requirements.txt
├── README.md
└── models/
    └── heart_knn_model.pkl# Heart Disease Prediction App (KNN)

An interactive web application built with **Python**, **scikit-learn**, and **Streamlit** that predicts heart disease risk using a K-Nearest Neighbors (KNN) machine learning model.

## Features
- Clean, two-column Streamlit interface for entering patient health parameters
- Real-time prediction using a trained KNN model (`models/heart_knn_model.pkl`)
- Safe model loading with support for both `joblib` and `pickle` formats

## Input Features
The app accepts 13 standard clinical inputs:
1. Age (`age`)
2. Sex (`sex`)
3. Chest Pain Type (`cp`)
4. Resting Blood Pressure (`trestbps`)
5. Serum Cholesterol (`chol`)
6. Fasting Blood Sugar > 120 mg/dl (`fbs`)
7. Resting ECG Results (`restecg`)
8. Max Heart Rate Achieved (`thalach`)
9. Exercise Induced Angina (`exang`)
10. ST Depression (`oldpeak`)
11. Slope of Peak Exercise ST Segment (`slope`)
12. Number of Major Vessels (`ca`)
13. Thalassemia (`thal`)

## Project Structure
```text
heart-disease-prediction-knn/
├── app.py
├── requirements.txt
├── README.md
└── models/
    └── heart_knn_model.pkl