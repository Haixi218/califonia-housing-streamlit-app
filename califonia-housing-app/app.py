import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


from sklearn.datasets import fetch_california_housing
housing = fetch_california_housing()
df = pd.DataFrame(housing.data, columns=housing.feature_names)
df['MedHouseVal'] = housing.target * 100000

st.title("California Housing Data (1990)")

min_price = st.slider("Minimal Median Price", 0, 500001, 200000)

st.sidebar.header("Filters")
location_types = df['HouseAge'].unique().astype(str)
selected_locations = st.sidebar.multiselect("Location Type (House Age)", location_types)

income_level = st.sidebar.radio(
    "Income Level",
    ["Low (≤2.5)", "Medium (>2.5 & <4.5)", "High (≥4.5)"],
    index=0
)

filtered_df = df.copy()
filtered_df = filtered_df[filtered_df['MedHouseVal'] >= min_price]
if selected_locations:
    filtered_df = filtered_df[filtered_df['HouseAge'].astype(str).isin(selected_locations)]
if income_level == "Low (≤2.5)":
    filtered_df = filtered_df[filtered_df['MedInc'] <= 2.5]
elif income_level == "Medium (>2.5 & <4.5)":
    filtered_df = filtered_df[(filtered_df['MedInc'] > 2.5) & (filtered_df['MedInc'] < 4.5)]
else:
    filtered_df = filtered_df[filtered_df['MedInc'] >= 4.5]

st.subheader("Housing Distribution Map")
map_fig = px.scatter_mapbox(
    filtered_df,
    lat="Latitude",
    lon="Longitude",
    color="MedHouseVal",
    size="MedHouseVal",
    zoom=3,
    mapbox_style="open-street-map",
    color_continuous_scale="reds"
)
st.plotly_chart(map_fig, use_container_width=True)

st.subheader("Median House Value Distribution")
hist_fig = px.histogram(
    filtered_df,
    x="MedHouseVal",
    nbins=30,
    color_discrete_sequence=["blue"]
)
st.plotly_chart(hist_fig, use_container_width=True)