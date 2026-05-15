import plotly.express as px
import pandas as pd

def grafico_top_importadores(df):

    top = (
        df.groupby(
            "Provável Importador"
        )["U$S FOB"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        top,
        x="Provável Importador",
        y="U$S FOB",
        title="Top 10 Clientes"
    )

    return fig

def grafico_paises_origem(df):

    paises = (
        df.groupby(
            "País de Origem"
        )["U$S FOB"]
        .sum()
        .reset_index()
    )

    fig = px.pie(
        paises,
        names="País de Origem",
        values="U$S FOB",
        title="Países de Origem"
    )

    return fig

def grafico_regimes(df):

    regimes = (
        df.groupby("Régimen")
        ["U$S FOB"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        regimes,
        x="Régimen",
        y="U$S FOB",
        title="Regimes Mais Utilizados"
    )

    return fig

###

def grafico_cif_anual(df):

    anual = (
        df.groupby("Ano")["U$S CIF"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        anual,
        x="Ano",
        y="U$S CIF",
        markers=True,
        title="Evolução Anual CIF"
    )

    return fig

def grafico_fob_anual(df):

    anual = (
        df.groupby("Ano")["U$S FOB"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        anual,
        x="Ano",
        y="U$S FOB",
        markers=True,
        title="Evolução Anual FOB"
    )

    return fig

def grafico_preco_kg(df):

    anual = (
        df.groupby("Ano")
        .agg({
            "U$S FOB": "sum",
            "Kgs. Líquidos": "sum"
        })
        .reset_index()
    )

    anual["Preço/Kg"] = (
        anual["U$S FOB"]
        /
        anual["Kgs. Líquidos"]
    )

    fig = px.line(
        anual,
        x="Ano",
        y="Preço/Kg",
        markers=True,
        title="Preço Médio por Kg"
    )

    return fig

def grafico_frete_percentual(df):

    anual = (
        df.groupby("Ano")
        .agg({
            "Frete": "sum",
            "U$S FOB": "sum"
        })
        .reset_index()
    )

    anual["Frete %"] = (
        anual["Frete"]
        /
        anual["U$S FOB"]
    ) * 100

    fig = px.line(
        anual,
        x="Ano",
        y="Frete %",
        markers=True,
        title="Frete como % do FOB"
    )

    return fig

def grafico_top_origens(df):

    top = (
        df.groupby("País de Origem")
        ["U$S FOB"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        top,
        x="U$S FOB",
        y="País de Origem",
        orientation="h",
        color="País de Origem",
        title="Top 10 Países de Origem"
    )

    return fig

def grafico_frete_pais(df):

    paises = (
        df.groupby("País de Origem")
        .agg({
            "Frete": "sum",
            "U$S FOB": "sum"
        })
        .reset_index()
    )

    paises["Frete %"] = (
        paises["Frete"]
        /
        paises["U$S FOB"]
    ) * 100

    paises = (
        paises.sort_values(
            "Frete %",
            ascending=False
        )
        .head(10)
    )

    fig = px.bar(
        paises,
        x="Frete %",
        y="País de Origem",
        orientation="h",
        color="País de Origem",
        title="Frete % por País"
    )

    return fig