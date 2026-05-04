import os
import streamlit as st
import requests

API_URL = os.getenv("API_URL", "http://localhost:5001/predict")
LABELS = {0: "Iris Setosa", 1: "Iris Versicolor", 2: "Iris Virginica"}

st.title("Iris Flower Classifier")

sepal_length = st.number_input("Sepal Length (cm)", min_value=0.0, value=5.1, step=0.1)
sepal_width  = st.number_input("Sepal Width (cm)",  min_value=0.0, value=3.5, step=0.1)
petal_length = st.number_input("Petal Length (cm)", min_value=0.0, value=1.4, step=0.1)
petal_width  = st.number_input("Petal Width (cm)",  min_value=0.0, value=0.2, step=0.1)

if st.button("Dự đoán"):
    try:
        res = requests.post(API_URL, json={"features": [sepal_length, sepal_width, petal_length, petal_width]})
        pred = res.json()["prediction"]
        st.success(f"Kết quả: **{LABELS[pred]}** (class {pred}) sepal_length : {sepal_length}")
    except Exception as e:
        st.error(f"Lỗi kết nối API: {e}")
