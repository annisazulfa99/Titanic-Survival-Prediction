import streamlit as st
import pandas as pd
import joblib

# Memuat model Machine Learning
model = joblib.load("titanic_model.pkl")

# Konfigurasi halaman
st.set_page_config(
    page_title="Titanic Survival Prediction",
    page_icon="🚢",
    layout="centered"
)

# Judul website
st.title("🚢 Titanic Survival Prediction")

# Deskripsi
st.write(
    "Website ini digunakan untuk memprediksi kemungkinan "
    "keselamatan penumpang kapal Titanic menggunakan Machine Learning."
)

st.info("Masukkan data penumpang untuk melakukan prediksi.")


st.subheader("Passenger Information")

col1, col2 = st.columns(2)

with col1:
    pclass = st.selectbox("Ticket Class", [1, 2, 3])
    sex = st.selectbox("Gender", ["Male", "Female"])
    age = st.number_input("Age", min_value=0, max_value=100, value=25)
    sibsp = st.number_input("Siblings/Spouses", min_value=0, max_value=10, value=0)

with col2:
    parch = st.number_input("Parents/Children", min_value=0, max_value=10, value=0)
    fare = st.number_input("Ticket Fare", min_value=0.0, value=30.0)
    embarked = st.selectbox("Port of Embarkation", ["C", "Q", "S"])
# Tombol prediksi
if st.button("Predict Survival"):

    # Encoding fitur kategorikal
    sex_value = 1 if sex == "Female" else 0

    embarked_q = 1 if embarked == "Q" else 0
    embarked_s = 1 if embarked == "S" else 0

    # Menyiapkan data input
    input_data = pd.DataFrame([{
        "Pclass": pclass,
        "Sex": sex_value,
        "Age": age,
        "SibSp": sibsp,
        "Parch": parch,
        "Fare": fare,
        "Embarked_Q": embarked_q,
        "Embarked_S": embarked_s
    }])

    # Melakukan prediksi
    prediction = model.predict(input_data)

    # Menampilkan hasil
    if prediction[0] == 1:
        st.success("Penumpang diprediksi SELAMAT!")
    else:
        st.error("Penumpang diprediksi TIDAK SELAMAT.")