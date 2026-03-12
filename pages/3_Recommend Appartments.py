

import streamlit as st
import pickle
import pandas as pd
import numpy as np

st.set_page_config(page_title="Recommend Apartments", page_icon="🏢", layout="wide")

# -------- LOAD DATA --------
location_df = pickle.load(open('datasets/location_distance.pkl', 'rb'))
cosine_sim1 = pickle.load(open('datasets/cosine_sim1.pkl', 'rb'))
cosine_sim2 = pickle.load(open('datasets/cosine_sim2.pkl', 'rb'))
cosine_sim3 = pickle.load(open('datasets/cosine_sim3.pkl', 'rb'))

# -------- RECOMMEND FUNCTION --------
def recommend_properties_with_scores(property_name, top_n=5):

    cosine_sim_matrix = 0.5*cosine_sim1 + 0.8*cosine_sim2 + 1*cosine_sim3

    sim_scores = list(enumerate(cosine_sim_matrix[location_df.index.get_loc(property_name)]))

    sorted_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

    top_indices = [i[0] for i in sorted_scores[1:top_n+1]]
    top_scores = [i[1] for i in sorted_scores[1:top_n+1]]

    top_properties = location_df.index[top_indices].tolist()

    recommendations_df = pd.DataFrame({
        'Property Name': top_properties,
        'Similarity Score': top_scores
    })

    return recommendations_df


# -------- PAGE TITLE --------
st.title("🏢 Apartment Recommendation System")

st.markdown("""
Find **nearby apartments** and get **similar property recommendations**
using similarity algorithms based on property features and location.
""")

st.divider()

# -------- LOCATION SEARCH --------
st.header("📍 Search Nearby Apartments")

col1, col2 = st.columns(2)

with col1:
    selected_location = st.selectbox(
        "Select Location",
        sorted(location_df.columns.to_list())
    )

with col2:
    radius = st.number_input(
        "Radius (KM)",
        min_value=1,
        step=1
    )

if st.button("🔍 Search Nearby Locations"):

    result_ser = location_df[location_df[selected_location] < radius*1000][selected_location].sort_values().to_dict()

    if len(result_ser) == 0:
        st.warning("No apartments found within the specified radius.")
    else:

        result_df = pd.DataFrame({
            "Apartment": result_ser.keys(),
            "Distance (KM)": [round(v/1000,2) for v in result_ser.values()]
        })

        st.success(f"{len(result_df)} apartments found within {radius} KM")

        st.dataframe(result_df, use_container_width=True)

st.divider()

# -------- RECOMMENDATION --------
st.header("🏠 Find Similar Apartments")

selected_appartment = st.selectbox(
    "Select Apartment",
    sorted(location_df.index.to_list())
)

if st.button("✨ Recommend Similar Apartments"):

    recommendation_df = recommend_properties_with_scores(selected_appartment)

    # Round similarity score
    recommendation_df['Similarity Score'] = recommendation_df['Similarity Score'].round(3)

    st.subheader("Top Recommended Apartments")

    st.dataframe(
        recommendation_df,
        use_container_width=True
    )