import streamlit as st
import pandas as pd
import plotly_express as px

st.header("Análisis de anuncios de vehículos en USA")

st.write("🚀 ¡Streamlit está funcionando!")

df = pd.read_csv("vehicles_us.csv")
st.write("📌 Dataset cargado. Filas:", df.shape[0])

if st.button("Mostrar histograma de precios"):
    st.write("### Histograma de precios")
    fig = px.histogram(df, x="price")
    st.plotly_chart(fig)

if st.button("Mostrar scatter de precio vs año"):
    st.write("### Precio vs Año del modelo")
    fig2 = px.scatter(df, x="model_year", y="price", opacity=0.5)
    st.plotly_chart(fig2)
