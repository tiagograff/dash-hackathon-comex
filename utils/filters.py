import streamlit as st
import pandas as pd

def filter_year(df):

    df_historico = df[
        df["Ano"] <= 2025
    ]

    ano_min = int(
        df_historico["Ano"].min()
    )

    ano_max = int(
        df_historico["Ano"].max()
    )

    intervalo = st.sidebar.slider(
        "Período Histórico",
        min_value=ano_min,
        max_value=ano_max,
        value=(ano_min, ano_max)
    )

    incluir_2026 = st.sidebar.checkbox(
        "Incluir dados parciais de 2026",
        value=False
    )

    df_filtrado = df[
        (
            df["Ano"] >= intervalo[0]
        )
        &
        (
            df["Ano"] <= intervalo[1]
        )
    ]

    if incluir_2026:

        df_2026 = df[
            df["Ano"] == 2026
        ]

        df_filtrado = pd.concat(
            [
                df_filtrado,
                df_2026
            ]
        )

    return df_filtrado


def aplicar_filtros_operacoes(df):

    st.sidebar.title("Filtros")

    df_filtrado = filter_year(df)

    paises = st.sidebar.multiselect(
        "País de Origem",
        options=sorted(
            df[
                "País de Origem"
            ]
            .dropna()
            .unique()
        )
    )

    fornecedores = st.sidebar.multiselect(
        "Concorrentes",
        options=sorted(
            df[
                "Provável Fornecedor"
            ]
            .dropna()
            .unique()
        )
    )

    if paises:

        df_filtrado = df_filtrado[
            df_filtrado[
                "País de Origem"
            ].isin(paises)
        ]

    if fornecedores:

        df_filtrado = df_filtrado[
            df_filtrado[
                "Provável Fornecedor"
            ].isin(fornecedores)
        ]

    return df_filtrado