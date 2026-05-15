import streamlit as st
from utils.load_operations import (
    load_operacoes
)
from utils.filters import (
    aplicar_filtros_operacoes
)
from utils.operations import (
    total_cif, total_fob_operacoes, frete_percentual, quantidade_fornecedores,quantidade_importadores, preco_medio_kg
)
from utils.charts_operations import (
    grafico_top_importadores,
    grafico_paises_origem,
    grafico_regimes,
    grafico_cif_anual,
    grafico_fob_anual,
    grafico_preco_kg,
    grafico_frete_percentual,
    grafico_top_origens,
    grafico_frete_pais
)

#Load data
df_operacoes = load_operacoes()

df_filtrado = aplicar_filtros_operacoes(
    df_operacoes
)

# Título

st.title("Operações de Importação")

# Cards

col1, col2, col3 = st.columns(3)

col1.metric(
    "CIF Total",
    f"US$ {total_cif(df_filtrado):,.0f}"
)

col2.metric(
    "FOB Total",
    f"US$ {total_fob_operacoes(df_filtrado):,.0f}"
)

col3.metric(
    "Frete Médio %",
    f"{frete_percentual(df_filtrado):.2f}%"
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Preço Médio/Kg",
    f"US$ {preco_medio_kg(df_filtrado):.2f}"
)

col5.metric(
    "Clientes",
    quantidade_importadores(df_filtrado)
)

col6.metric(
    "Fornecedores",
    quantidade_fornecedores(df_filtrado)
)

## Gráficos

fig_importadores = grafico_top_importadores(
    df_filtrado
)

fig_origem = grafico_paises_origem(
    df_filtrado
)

fig_regimes = grafico_regimes(
    df_filtrado
)

st.plotly_chart(
    fig_importadores,
    use_container_width=True
)

st.plotly_chart(
    fig_origem,
    use_container_width=True
)

st.plotly_chart(
    fig_regimes,
    use_container_width=True
)

###

fig_cif = grafico_cif_anual(
    df_filtrado
)

fig_fob = grafico_fob_anual(
    df_filtrado
)

fig_preco = grafico_preco_kg(
    df_filtrado
)

fig_frete = grafico_frete_percentual(
    df_filtrado
)

fig_origem_tempo = grafico_top_origens(
    df_filtrado
)

fig_correlacao = grafico_frete_pais(
    df_filtrado
)

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        fig_cif,
        use_container_width=True
    )

with col2:
    st.plotly_chart(
        fig_fob,
        use_container_width=True
    )

col3, col4 = st.columns(2)

with col3:
    st.plotly_chart(
        fig_preco,
        use_container_width=True
    )

with col4:
    st.plotly_chart(
        fig_frete,
        use_container_width=True
    )

st.plotly_chart(
    fig_origem_tempo,
    use_container_width=True
)

st.plotly_chart(
    fig_correlacao,
    use_container_width=True
)