import streamlit as st

st.set_page_config(
    page_title="Heart Attack Risk Prediction",
    layout="centered"
)

st.title("Heart Attack Risk Classification")

Age = st.number_input("Age", 20, 100, 25)

RestingBP = st.number_input(
    "Resting Blood Pressure",
    0,
    300,
    120
)

Cholesterol = st.number_input(
    "Cholesterol",
    0,
    600,
    200
)

FastingBS = st.selectbox(
    "Fasting Blood Sugar",
    (0, 1)
)

MaxHR = st.number_input(
    "Maximum Heart Rate",
    60,
    250,
    150
)

Oldpeak = st.number_input(
    "Oldpeak",
    -3.0,
    10.0,
    1.0
)

gender = st.selectbox(
    "Gender",
    ("M", "F")
)

ChestPainType = st.selectbox(
    "Chest Pain Type",
    ("ATA", "NAP", "ASY", "TA")
)

RestingECG = st.selectbox(
    "Resting ECG",
    ("Normal", "ST", "LVH")
)

ExerciseAngina = st.selectbox(
    "Exercise Angina",
    ("N", "Y")
)

ST_Slope = st.selectbox(
    "ST Slope",
    ("Up", "Flat", "Down")
)

if st.button("Predict"):

    score = 0

    if Age > 50:
        score += 1

    if RestingBP > 140:
        score += 1

    if Cholesterol > 240:
        score += 1

    if FastingBS == 1:
        score += 1

    if MaxHR < 120:
        score += 1

    if Oldpeak > 2:
        score += 1

    if gender == "M":
        score += 1

    if ChestPainType == "ASY":
        score += 1

    if RestingECG == "ST":
        score += 1

    if ExerciseAngina == "Y":
        score += 1

    if ST_Slope == "Flat":
        score += 1

    if score >= 5:
        st.error("High Risk of Heart Attack")
    else:
        st.success("Low Risk of Heart Attack")