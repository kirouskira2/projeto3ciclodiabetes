import streamlit as st
import requests

st.set_page_config(page_title="Predição de Diabetes", page_icon="🩺", layout="centered")

st.title("🩺 Predição de Diabetes")

st.write("Preencha os dados abaixo para prever a chance de diabetes.")

col1, col2 = st.columns(2)

with col1:
    pregnancies = st.number_input("Pregnancies", min_value=0, step=1)
    glucose = st.number_input("Glucose", min_value=0)
    blood_pressure = st.number_input("Blood Pressure", min_value=0)
    skin_thickness = st.number_input("Skin Thickness", min_value=0)

with col2:
    insulin = st.number_input("Insulin", min_value=0)
    bmi = st.number_input("BMI", min_value=0.0)
    dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0)
    age = st.number_input("Age", min_value=1, step=1)

if st.button("🔍 Prever", use_container_width=True):
    data = {
        "pregnancies": pregnancies,
        "glucose": glucose,
        "blood_pressure": blood_pressure,
        "skin_thickness": skin_thickness,
        "insulin": insulin,
        "bmi": bmi,
        "dpf": dpf,
        "age": age
    }

    try:
        response = requests.post("http://127.0.0.1:5000/predict", json=data)

        if response.status_code == 200:
            result = response.json()["prediction"]

            if result == 1:
                st.error("⚠ Alta chance de diabetes")
            else:
                st.success("✔ Baixa chance de diabetes")
        else:
            st.error("Erro na API.")

    except:
        st.error("❌ Não foi possível conectar ao servidor Flask.")
