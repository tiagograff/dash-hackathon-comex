import plotly.express as px


def line_chart(df):

    fig = px.line(
        df,
        x="Mês",
        y="Valor FOB",
        color="Ano",
        markers=True
    )

    return fig