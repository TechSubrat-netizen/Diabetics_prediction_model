import pandas as pd
import streamlit as st
import joblib

# Page Configuration
st.set_page_config(
    page_title="Diabetes Prediction App",
    page_icon="🩺",
    layout="centered"
)

# Custom CSS Styling
st.markdown("""
    <style>

    .main {
        background-color: #f5f7fa;
    }

    .title {
        text-align: center;
        font-size: 42px;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 10px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        color: gray;
        margin-bottom: 30px;
    }

    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-size: 18px;
        border-radius: 10px;
        height: 50px;
        border: none;
        transition: 0.3s;
    }

    .stButton>button:hover {
        background-color: #125d98;
        color: white;
    }

    .result-box {
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        font-size: 22px;
        font-weight: bold;
        margin-top: 20px;
    }

    </style>
""", unsafe_allow_html=True)

# Title
st.markdown(
    "<div class='title'>🩺 Diabetes Prediction App</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Fill all patient details below</div>",
    unsafe_allow_html=True
)

# Load Model and Scaler
model = joblib.load('diabetics_prediction.pkl')
scaler = joblib.load('scaler.pkl')

# Create Two Columns
col1, col2 = st.columns(2)

with col1:

    pregnancies = st.number_input(
        "Pregnancies",
        min_value=0,
        max_value=20,
        value=0,
        step=1
    )

    glucose = st.number_input(
        "Glucose",
        min_value=0,
        max_value=300,
        value=0
    )

    blood_pressure = st.number_input(
        "Blood Pressure",
        min_value=0,
        max_value=200,
        value=0
    )

    skin_thickness = st.number_input(
        "Skin Thickness",
        min_value=0,
        max_value=100,
        value=0
    )

with col2:

    insulin = st.number_input(
        "Insulin",
        min_value=0,
        max_value=900,
        value=0
    )

    bmi = st.number_input(
        "BMI",
        min_value=0.0,
        max_value=70.0,
        value=0.0,
        step=0.1
    )

    dpf = st.number_input(
        "Diabetes Pedigree Function",
        min_value=0.0,
        max_value=3.0,
        value=0.0,
        step=0.01
    )

    age = st.number_input(
        "Age",
        min_value=0,
        max_value=120,
        value=0,
        step=1
    )

# Prediction Button
if st.button("Predict Diabetes"):

    # Validation
    if (
        glucose == 0 or
        blood_pressure == 0 or
        skin_thickness == 0 or
        insulin == 0 or
        bmi == 0 or
        dpf == 0 or
        age == 0
    ):

        st.error("⚠️ Please fill all the details.")

    else:

        # Create DataFrame
        input_data = pd.DataFrame([[
            pregnancies,
            glucose,
            blood_pressure,
            skin_thickness,
            insulin,
            bmi,
            dpf,
            age
        ]], columns=[
            'Pregnancies',
            'Glucose',
            'BloodPressure',
            'SkinThickness',
            'Insulin',
            'BMI',
            'DiabetesPedigreeFunction',
            'Age'
        ])

        # Scale Data
        scaled_data = scaler.transform(input_data)

        # Prediction
        prediction = model.predict(scaled_data)

        # Probability
        probability = model.predict_proba(scaled_data)

        confidence = max(probability[0]) * 100

        st.markdown("---")

        st.subheader("Prediction Result")

        # Result Display
        if prediction[0] == 1:

            st.error(
                f"⚠️ Patient is Diabetic\n\nConfidence Score: {confidence:.2f}%"
            )

        else:

            st.success(
                f"✅ Patient is Not Diabetic\n\nConfidence Score: {confidence:.2f}%"
            )

# Footer
st.markdown("---")

st.markdown(
    "<center>Made with ❤️ using Streamlit</center>",
    unsafe_allow_html=True
)