import plotly.express as px

ordem_meses = {
    "01. Janeiro": 1,
    "02. Fevereiro": 2,
    "03. Março": 3,
    "04. Abril": 4,
    "05. Maio": 5,
    "06. Junho": 6,
    "07. Julho": 7,
    "08. Agosto": 8,
    "09. Setembro": 9,
    "10. Outubro": 10,
    "11. Novembro": 11,
    "12. Dezembro": 12
}

## 

def gerar_media_historica(df):

    sazonalidade_df = (
        df[df["Ano"] != 2026]
        .groupby("Mês")["Valor FOB"]
        .mean()
        .reset_index()
    )

    sazonalidade_df["Ordem"] = (
        sazonalidade_df["Mês"]
        .map(ordem_meses)
    )

    sazonalidade_df = sazonalidade_df.sort_values(
        "Ordem"
    )

    return sazonalidade_df

## grafico

def grafico_sazonalidade(df):

    fig = px.bar(
        df,
        x="Mês",
        y="Valor FOB",
        title="Média Histórica Mensal",
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="Mês",
        yaxis_title="Valor FOB (US$)"
    )

    return fig

def heatmap_sazonalidade(df):

    heatmap_df = (
        df.pivot_table(
            values="Valor FOB",
            index="Ano",
            columns="Mês",
            aggfunc="sum"
        )
    )

    fig = px.imshow(
        heatmap_df,
        aspect="auto",
        title="Heatmap de Sazonalidade"
    )

    return fig