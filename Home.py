
import streamlit as st

st.set_page_config(
    page_title="Real Estate Intelligence System",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 Real Estate Intelligence System")

st.markdown("""
Welcome to the **Real Estate Analytics Platform**.

This application uses **Machine Learning and Data Analysis** to help users:
- Predict property prices
- Analyze real estate trends
- Discover similar apartments
""")

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📈 Price Prediction")
    st.write("""
    Predict the **estimated price of a property** based on:
    - location
    - area
    - bedrooms
    - furnishing
    - luxury category
    """)
    st.info("Use the sidebar → Price Predictor")

with col2:
    st.subheader("📊 Market Analytics")
    st.write("""
    Explore **real estate insights** such as:
    - price distribution
    - sector price comparison
    - BHK trends
    - area vs price analysis
    """)
    st.info("Use the sidebar → Analysis")

with col3:
    st.subheader("🏢 Apartment Recommendation")
    st.write("""
    Get **similar apartment recommendations**
    using similarity algorithms based on:
    - location
    - features
    - amenities
    """)
    st.info("Use the sidebar → Recommend Apartments")

st.divider()

st.success("👈 Use the sidebar to navigate through the application.")