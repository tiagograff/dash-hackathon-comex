import streamlit as st

st.set_page_config(
    page_title="Dashboard Comércio Exterior",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

with st.sidebar:
    st.title("Navegação")

st.title("📊 Dashboard de Comércio Exterior")

st.markdown(
    """
    ## Análise de Exportações Brasil → Paraguai

    Este dashboard foi desenvolvido para análise estratégica de:

    - Exportações brasileiras
    - Operações de importação no Paraguai
    - Sazonalidade histórica
    - Forecast de mercado
    - Concorrência internacional
    - Clientes e fornecedores
    - Tendências de preço, FOB e frete

    ---
    """
)

col1, col2 = st.columns(2)

with col1:

    st.subheader("📈 Visão Geral")

    st.markdown(
        """
        A página **Visão Geral** contém:

        - KPIs históricos
        - Evolução FOB
        - Sazonalidade
        - Heatmap mensal
        - Forecast 2026–2028
        - Aderência das projeções
        """
    )

with col2:

    st.subheader("🚢 Operações de Importação")

    st.markdown(
        """
        A página **Operações** contém:

        - Clientes
        - Concorrentes
        - Países de origem
        - Regimes de importação
        - FOB x CIF
        - Frete percentual
        - Preço médio/kg
        - Participação de mercado
        """
    )

st.divider()

st.subheader("📌 Objetivo do Projeto")

st.markdown(
    """
    O objetivo do dashboard é transformar dados brutos de comércio exterior em:

    - insights estratégicos;
    - visualizações intuitivas;
    - apoio à tomada de decisão;
    - identificação de tendências e sazonalidades;
    - acompanhamento competitivo do mercado.
    """
)

st.divider()

st.caption(
    "Projeto desenvolvido em Streamlit + Python + Plotly"
)