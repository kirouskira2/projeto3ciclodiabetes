import streamlit as st
import requests

st.set_page_config(page_title="Predição de Diabetes", page_icon="🩺", layout="centered")

st.title("🩺 Predição de Diabetes")

st.write("Preencha os dados abaixo para prever a chance de diabetes.")

col1, col2 = st.columns(2)

with col1:
    pregnancies = st.number_input("Gravidez (Nº de vezes)", min_value=0, step=1, help="Número de vezes que engravidou. Alterações hormonais podem influenciar.")
    glucose = st.number_input("Glicose (mg/dL)", min_value=0, help="Nível de glicose no sangue (concentração de plasma).")
    blood_pressure = st.number_input("Pressão Arterial (mm Hg)", min_value=0, help="Pressão arterial diastólica.")
    skin_thickness = st.number_input("Espessura da Pele (mm)", min_value=0, help="Espessura da dobra cutânea do tríceps. Indica gordura corporal.")

with col2:
    insulin = st.number_input("Insulina (mu U/ml)", min_value=0, help="Insulina sérica de 2 horas.")
    bmi = st.number_input("IMC", min_value=0.0, help="Índice de Massa Corporal (Peso / Altura²).")
    dpf = st.number_input("Histórico Familiar (DPF)", min_value=0.0, help="Função de Pedigree: calcula a probabilidade baseada na história familiar de diabetes.")
    age = st.number_input("Idade", min_value=1, step=1)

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
