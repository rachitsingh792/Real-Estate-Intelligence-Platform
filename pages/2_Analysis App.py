

import streamlit as st
import pandas as pd
import plotly.express as px
import pickle
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Analytics Dashboard", page_icon="📊")

st.title("📊 Real Estate Market Analytics")

st.markdown("Explore insights about **property prices, sectors, and market trends**.")

st.divider()

# -------- LOAD DATA --------
new_df = pd.read_csv('datasets/data_viz1.csv')
feature_text = pickle.load(open('datasets/feature_text.pkl','rb'))

group_df = new_df.groupby('sector')[['price','price_per_sqft','built_up_area','latitude','longitude']].mean()

# -------- MAP --------
st.header("📍 Sector Price per Sqft Map")

fig = px.scatter_mapbox(
    group_df,
    lat="latitude",
    lon="longitude",
    color="price_per_sqft",
    size="built_up_area",
    zoom=10,
    hover_name=group_df.index,
    color_continuous_scale=px.colors.cyclical.IceFire,
    mapbox_style="open-street-map",
    height=600
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# -------- WORD CLOUD --------
st.header("🏷 Property Feature Wordcloud")

wordcloud = WordCloud(
    width=900,
    height=400,
    background_color='white',
    stopwords=set(['s']),
    min_font_size=10
).generate(feature_text)

fig_wc = plt.figure(figsize=(10,5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off")

st.pyplot(fig_wc)

st.divider()




# -------- AREA VS PRICE --------
st.header("📐 Area vs Price Analysis")

property_type = st.selectbox(
    "Select Property Type",
    ['flat', 'house']
)

fig1 = px.scatter(
    new_df[new_df['property_type'] == property_type],
    x="built_up_area",
    y="price",
    color="bedRoom"
)

st.plotly_chart(fig1, use_container_width=True)

st.divider()

# -------- BHK PIE CHART --------
st.header("🏠 BHK Distribution")

sector_options = new_df['sector'].unique().tolist()
sector_options.insert(0, 'overall')

selected_sector = st.selectbox('Select Sector', sector_options)

if selected_sector == 'overall':
    fig2 = px.pie(new_df, names='bedRoom')
else:
    fig2 = px.pie(new_df[new_df['sector'] == selected_sector], names='bedRoom')

st.plotly_chart(fig2, use_container_width=True)

st.divider()

# -------- BHK PRICE COMPARISON --------
st.header("💰 BHK Price Comparison")

temp_df = new_df[new_df['bedRoom'] <= 4]

fig3 = px.box(
    temp_df,
    x='bedRoom',
    y='price'
)

st.plotly_chart(fig3, use_container_width=True)

st.divider()

# -------- PRICE DISTRIBUTION --------
st.header("📈 Price Distribution by Property Type")

fig4 = plt.figure(figsize=(10,4))

sns.distplot(new_df[new_df['property_type'] == 'house']['price'])
sns.distplot(new_df[new_df['property_type'] == 'flat']['price'])

plt.legend(['House','Flat'])

st.pyplot(fig4)