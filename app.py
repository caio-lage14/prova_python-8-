import streamlit as st
import pandas as pd
import plotly.express as px

dados =  r"numero_veiculos.csv"

csv = pd.read_csv(
    dados,
    sep=";",
    decimal=".",
    encoding="utf-8-sig"
    )

st.title("Frota de veículos dos municípios de Minas Gerais em 2025.")
st.header("Veiculos por municipio")

st.sidebar.header("🔍 Filtros")

selecionados = st.sidebar.multiselect(
    "Escolha",
    options=["Tabela", "Grafico"],
    default=["Tabela", "Grafico"],
)

st.dataframe(csv,use_container_width=True, hide_index=True)


st.subheader("Fonte: https://basedosdados.org/.")