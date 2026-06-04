import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("happy.csv")

st.title("In Search for Happiness")
x = st.selectbox("Choose data for x-axis:",
                 (df.columns[2], df.columns[1], df.columns[6]))
y = st.selectbox("Choose data for y-axis:",
                 (df.columns[2], df.columns[1], df.columns[6]))

st.subheader(f"{x} and {y}")

figure = px.scatter(data_frame=df, x=df[x], y=df[y],
                    labels={"x": x, "y": y})
st.plotly_chart(figure)



