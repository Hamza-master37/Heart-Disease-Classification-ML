import streamlit as st
import joblib
import numpy as np

# Page config
st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="centered"
)

# Load model
model = joblib.load('heart_disease_model.pkl')

# Title
st.markdown(
    "<h1 style='text-align: center; color: red;'>❤️ Heart Disease Prediction</h1>",
    unsafe_allow_html=True
)

st.write("### Enter patient medical information")

# ---------------- Inputs ----------------

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 1, 100)

    sex = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    cp = st.selectbox(
        "Chest Pain Type",
        [
            "Typical Angina",
            "Atypical Angina",
            "Non-anginal Pain",
            "Asymptomatic"
        ]
    )

    trestbps = st.number_input("Blood Pressure")

    chol = st.number_input("Cholesterol")

    fbs = st.selectbox(
        "High Blood Sugar",
        ["No", "Yes"]
    )

with col2:

    restecg = st.selectbox(
        "ECG Result",
        ["Normal", "Abnormal", "Hypertrophy"]
    )

    thalach = st.number_input("Maximum Heart Rate")

    exang = st.selectbox(
        "Exercise Angina",
        ["No", "Yes"]
    )

    oldpeak = st.number_input("Oldpeak", step=0.1)

    slope = st.selectbox(
        "Slope",
        ["Upsloping", "Flat", "Downsloping"]
    )

    ca = st.selectbox(
        "Number of Major Vessels",
        [0, 1, 2, 3]
    )

    thal = st.selectbox(
        "Thal",
        ["Normal", "Fixed Defect", "Reversible Defect", "Unknown"]
    )

# ---------------- Convert values ----------------

sex = 1 if sex == "Male" else 0

cp_map = {
    "Typical Angina": 0,
    "Atypical Angina": 1,
    "Non-anginal Pain": 2,
    "Asymptomatic": 3
}
cp = cp_map[cp]

fbs = 1 if fbs == "Yes" else 0

restecg_map = {
    "Normal": 0,
    "Abnormal": 1,
    "Hypertrophy": 2
}
restecg = restecg_map[restecg]

exang = 1 if exang == "Yes" else 0

slope_map = {
    "Upsloping": 0,
    "Flat": 1,
    "Downsloping": 2
}
slope = slope_map[slope]

thal_map = {
    "Normal": 0,
    "Fixed Defect": 1,
    "Reversible Defect": 2,
    "Unknown": 3
}
thal = thal_map[thal]

# ---------------- Prediction ----------------

if st.button("Predict"):

    data = np.array([[age, sex, cp, trestbps, chol,
                      fbs, restecg, thalach,
                      exang, oldpeak, slope,
                      ca, thal]])

    prediction = model.predict(data)

    st.write("")

    if prediction[0] == 1:
        st.error("⚠️ High risk of heart disease detected")
    else:
        st.success("✅ No heart disease detected")