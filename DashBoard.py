import streamlit as st
import pandas as pd
import plotly.express as px
import os
from apis import apod_generator

# in the terminal run: streamlit run dashboard.py
# if prompts you to enter email, just press enter/return
# if streamlit not recognized, run:
#   python -m streamlit run dashboard.py

st.title("Water Quality Dashboard")
st.header("Internship Ready Software Development")
st.subheader("Richard Laboris")
st.divider()

df = pd.read_csv("biscayneBay_waterquality.csv")

tab1, tab2, tab3, tab4 = st.tabs(
    ["Descriptive Statistics",
     "2d Plots",
     "3d Plots",
     "NASA APOD"]
)

with tab1:
    st.subheader("Raw Data")
    st.dataframe(df)
    st.divider()
    st.subheader("Descriptive Statistics")
    st.dataframe(df.describe())

with tab2:
    st.subheader("Biscayne Bay Water Temperature Over Time")
    fig1 = px.line(df,
                   x="Time",
                   y="Temperature (c)")
    st.plotly_chart(fig1)
    st.subheader("Water Quality")
    fig2 = px.scatter(df,
                      x="ODO mg/L",
                      y="Temperature (c)",
                      color="pH")
    st.plotly_chart(fig2)

with tab3:
    st.subheader("Water Column Quality")
    fig3 = px.scatter_3d(df,
                         x="Longitude",
                         y="Latitude",
                         z="Total Water Column (m)",
                         color="Temperature (c)")
    fig3.update_scenes(zaxis_autorange="reversed")
    st.plotly_chart(fig3)

with tab4:
    st.header("NASA's Astronomy Picture of the Day")
    url = "https://api.nasa.gov/planetary/apod?api_key="
    response = apod_generator(url,os.getenv("NASA_API_KEY"))

    st.subheader("Information About the Image")
    st.dataframe(response)
    st.subheader("NASA's Astronomy Picture of the Day")
    st.image(response["url"])

