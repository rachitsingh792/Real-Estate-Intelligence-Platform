

import streamlit as st
import pickle
import pandas as pd
import numpy as np

import zipfile
import os
import pickle

# unzip pipeline if not present
if not os.path.exists("pipeline.pkl"):
    with zipfile.ZipFile("pipeline.zip", "r") as zip_ref:
        zip_ref.extractall()

st.set_page_config(page_title="Price Predictor", page_icon="💰", layout="wide")

# -------- LOAD FILES --------
with open('df.pkl', 'rb') as file:
    df = pickle.load(file)

with open('pipeline.pkl', 'rb') as file:
    pipeline = pickle.load(file)

# -------- TITLE --------
st.title("💰 Property Price Predictor")
st.markdown("Fill the property details below to **estimate the property price**.")

st.divider()

# -------- PROPERTY DETAILS --------
st.subheader("🏠 Property Details")

col1, col2, col3 = st.columns(3)

with col1:
    property_type = st.selectbox('Property Type', ['flat', 'house'])
    sector = st.selectbox('Sector', sorted(df['sector'].unique().tolist()))
    built_up_area = float(st.number_input('Built Up Area (sqft)', min_value=0.0))

with col2:
    bedrooms = float(st.selectbox('Bedrooms', sorted(df['bedRoom'].unique().tolist())))
    bathroom = float(st.selectbox('Bathrooms', sorted(df['bathroom'].unique().tolist())))
    balcony = st.selectbox('Balconies', sorted(df['balcony'].unique().tolist()))

with col3:
    property_age = st.selectbox('Property Age', sorted(df['agePossession'].unique().tolist()))
    floor_category = st.selectbox('Floor Category', sorted(df['floor_category'].unique().tolist()))
    furnishing_type = st.selectbox('Furnishing Type', sorted(df['furnishing_type'].unique().tolist()))

st.divider()

# -------- EXTRA FEATURES --------
st.subheader("✨ Additional Features")

col4, col5, col6 = st.columns(3)

with col4:
    servent_room = float(st.selectbox('Servant Room', [0.0, 1.0]))

with col5:
    store_room = float(st.selectbox('Store Room', [0.0, 1.0]))

with col6:
    luxery_category = st.selectbox('Luxury Category', sorted(df['luxury_category'].unique().tolist()))

st.divider()

# -------- PREDICT BUTTON --------
center = st.columns([3,2,3])

with center[1]:
    predict_button = st.button("🔍 Predict Price")

# -------- PREDICTION --------
if predict_button:

    data = [[property_type, sector, bedrooms, bathroom, balcony,
             property_age, built_up_area, servent_room, store_room,
             furnishing_type, luxery_category, floor_category]]

    columns = ['property_type', 'sector', 'bedRoom', 'bathroom', 'balcony',
               'agePossession', 'built_up_area', 'servant room', 'store room',
               'furnishing_type', 'luxury_category', 'floor_category']

    one_df = pd.DataFrame(data, columns=columns)

    base_price = np.expm1(pipeline.predict(one_df))[0]

    low = base_price - 0.22
    high = base_price + 0.22

    st.success(f"🏷 Estimated Price Range: **₹ {round(low,2)} Cr – ₹ {round(high,2)} Cr**")




