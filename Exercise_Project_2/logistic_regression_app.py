import streamlit as st
import numpy as np
import pandas as pd

# load the model
from joblib import load
model = load("classification_model.pkl")

# ---------- Page setup ----------
st.set_page_config(
    page_title="Heart Disease Model Demo",
    page_icon="🧠",
    layout="centered"
)

# Add some style for the form
st.html("""
<style>
    .st-key-patient_form {
        padding: 28px;
        border: 1px solid rgba(128, 128, 128, 0.2);
        border-radius: 18px;
        box-shadow: 0 8px 28px rgba(0, 0, 0, 0.15);
    }
</style>
""")

st.title("Heart Disease Model Demo")

with st.form(key='patient_form', border=False):
    left,right = st.columns(2)

    with left:
        age = st.number_input("Age",min_value=1, max_value=120, value=50)
        trestbps = st.number_input("Resting blood preasure (mmHg)", min_value=1, value = 120)

        sex_labels = {0:'Female', 1:"Male"}
        sex = st.selectbox("Gender",options=[0,1], format_func = lambda value:sex_labels[value])

        cp_labels = {0:'Typical Angina', 1:"Atypical Angina", 2:"Non-Anginal Pain", 3:"Asymptomatic"}
        cp = st.selectbox("Chest Pain Type", options=[0,1,2,3], format_func = lambda value : cp_labels[value])

        chol = st.number_input("Serum Cholestrol- (mg/Dl)", min_value=1, max_value=250, value=90)

        blood_sugar_labels = {0:'Yes', 1:"No"}
        fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl",options=[0,1], format_func= lambda value:blood_sugar_labels[value] )


    with right:
        rest_ecg_lables = {0:"Normal",1:"St-T Abnormality", 2:"Left Venticular Hypertrophy"}
        restecg = st.selectbox("Resting ECG Result", options=[0,1,2], format_func= lambda value:rest_ecg_lables[value])

        thalach = st.number_input("Maximum heart rate achieved (bpm)",min_value=1,value=150,step=1)

        exang_labels = {0: "No", 1: "Yes"}
        exang = st.selectbox("Exercise-induced angina",options=[0, 1],format_func=lambda value: exang_labels[value])

        oldpeak = st.number_input("ST depression (oldpeak)",min_value=0.0,value=1.0,step=0.1)

        slope_labels = {0: "Upsloping",1: "Flat",2: "Downsloping"}
        slope = st.selectbox("Slope of the peak exercise ST segment",options=[0, 1, 2],format_func=lambda value: slope_labels[value])

        ca = st.selectbox("Number of major vessels (ca)",options=[0, 1, 2, 3])

        thal_labels = {1: "Fixed defect",2: "Normal",3: "Reversible defect"}
        thal = st.selectbox("Thallium test result",options=[1, 2, 3],format_func=lambda value: thal_labels[value])


    left_space, button_column, right_space = st.columns([1, 2, 1])

    with button_column: submitted = st.form_submit_button( "Predict",type="primary",width="stretch")
    






if submitted:
    # Collect the user's values into one row
    new_patient = pd.DataFrame([{
        "age": age,
        "sex": sex,
        "cp": cp,
        "trestbps": trestbps,
        "chol": chol,
        "fbs": fbs,
        "restecg": restecg,
        "thalach": thalach,
        "exang": exang,
        "oldpeak": oldpeak,
        "slope": slope,
        "ca": ca,
        "thal": thal
    }])

    # Predict using the complete pipeline
    prediction = model.predict(new_patient)[0]
    probabilities = model.predict_proba(new_patient)[0]

    labels = {0: "No", 1: "Yes"}

    st.subheader("Model prediction")
    st.write(f"Heart disease class: **{labels[prediction]}**")

    





        










