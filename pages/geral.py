import streamlit as st
import plotly.express as px
from utils.load_data import load_data

from utils.filters import (
    filter_year
)

from utils.kpis import (
    total_fob,
    total_quantidade,
    preco_medio,
    total_registros,
    aderencia_forecast
)
from utils.seasonality import (
    gerar_media_historica,
    grafico_sazonalidade,
    heatmap_sazonalidade
)
from utils.forecast import (
    gerar_forecast,
    grafico_forecast
)

## config.
df = load_data()
df_2026 = df[df["Ano"] == 2026]

# Título

st.title("Exportações Brasil → Paraguai")

# DF filtrados
df_filtrado = filter_year(df)

# KPIs

col1, col2 = st.columns(2)

col1.metric(
    "Total FOB",
    f"US$ {total_fob(df_filtrado):,.0f}"
)

col2.metric(
    "Quantidade",
    f"{total_quantidade(df_filtrado):,.0f}"
)

col3, col4, col5 = st.columns(3)

col3.metric(
    "Preço Médio",
    f"US$ {preco_medio(df_filtrado):,.2f}"
)

col4.metric(
    "Registros",
    total_registros(df_filtrado)
)

col5.metric(
    "Aderência Forecast 2026",
    f"{aderencia_forecast(df_filtrado, df_2026, gerar_forecast(df_filtrado)):.1f}%"
)

fig = px.line(
    df_filtrado,
    x="Mês",
    y="Valor FOB",
    color="Ano",
    markers=True
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# SAZONALIDADE

media_historica = gerar_media_historica(
    df_filtrado
)

fig_sazonalidade = grafico_sazonalidade(
    media_historica
)

st.plotly_chart(
    fig_sazonalidade,
    use_container_width=True
)


# HEATMAP

fig_heatmap = heatmap_sazonalidade(
    df_filtrado
)

st.plotly_chart(
    fig_heatmap,
    use_container_width=True
)

# FORECAST

forecast_df = gerar_forecast(
    df_filtrado
)

fig_forecast = grafico_forecast(
    df_filtrado,
    forecast_df
)

st.plotly_chart(
    fig_forecast,
    use_container_width=True
)
