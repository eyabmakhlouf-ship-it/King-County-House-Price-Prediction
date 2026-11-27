
import streamlit as st
import pandas as pd
import joblib

# Configuration de la page
st.set_page_config(
    page_title="Prédiction des prix des maisons",
    page_icon="🏠",
    layout="centered"
)

# Charger le modèle
@st.cache_resource
def charger_modele():
    return joblib.load("model.joblib")

modele = charger_modele()

# Titre
st.title("🏠 Prédiction des prix des maisons")
st.write("Application de prédiction des prix des maisons à King County.")

st.subheader("Caractéristiques du logement")

# Formulaire
with st.form("formulaire_maison"):

    bedrooms = st.number_input("Bedrooms", 0, 20, 3)
    bathrooms = st.number_input("Bathrooms", 0.0, 10.0, 2.0, step=0.5)
    sqft_living = st.number_input("Sqft living", 100, 15000, 1500)
    sqft_lot = st.number_input("Sqft lot", 100, 1000000, 5000)
    floors = st.number_input("Floors", 1.0, 4.0, 1.0, step=0.5)

    waterfront = st.selectbox("Waterfront", [0, 1])
    view = st.selectbox("View", [0, 1, 2, 3, 4])
    condition = st.selectbox("Condition", [1, 2, 3, 4, 5])
    grade = st.number_input("Grade", 1, 13, 7)

    sqft_above = st.number_input("Sqft above", 100, 10000, 1200)
    sqft_basement = st.number_input("Sqft basement", 0, 5000, 300)
    yr_built = st.number_input("Year built", 1900, 2026, 2000)
    yr_renovated = st.number_input("Year renovated", 0, 2026, 0)

    zipcode = st.number_input("Zipcode", 98001, 98199, 98001)

    lat = st.number_input("Latitude", 47.0, 48.0, 47.5, format="%.6f")
    long = st.number_input("Longitude", -123.0, -121.0, -122.0, format="%.6f")

    sqft_living15 = st.number_input("Sqft living 15", 100, 10000, 1500)
    sqft_lot15 = st.number_input("Sqft lot 15", 100, 1000000, 5000)

    year = st.number_input("Sale year", 2014, 2015, 2015)
    month = st.number_input("Sale month", 1, 12, 5)
    day = st.number_input("Sale day", 1, 31, 1)

    bouton = st.form_submit_button("Prédire le prix")

# Prédiction
if bouton:

    donnees = pd.DataFrame([{
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "sqft_living": sqft_living,
        "sqft_lot": sqft_lot,
        "floors": floors,
        "waterfront": waterfront,
        "view": view,
        "condition": condition,
        "grade": grade,
        "sqft_above": sqft_above,
        "sqft_basement": sqft_basement,
        "yr_built": yr_built,
        "yr_renovated": yr_renovated,
        "zipcode": zipcode,
        "lat": lat,
        "long": long,
        "sqft_living15": sqft_living15,
        "sqft_lot15": sqft_lot15,
        "year": year,
        "month": month,
        "day": day
    }])

    prediction = modele.predict(donnees)[0]

    st.success("Prédiction effectuée avec succès !")

    st.subheader("Prix estimé de la maison")
    st.metric("Prix prédit", f"{prediction:,.2f} $")
