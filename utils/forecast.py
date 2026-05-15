import pandas as pd
import plotly.express as px

from sklearn.linear_model import LinearRegression
# dados anuais
def gerar_serie_anual(df):

    serie = (
        df.groupby("Ano")["Valor FOB"]
        .sum()
        .reset_index()
    )

    return serie

# média móvel
def media_movel(df, janela=3):

    df = df.copy()

    df["Média Móvel"] = (
        df["Valor FOB"]
        .rolling(window=janela)
        .mean()
    )

    return df

# regressão lienar (tendência histórica)
def gerar_forecast(df):

    serie = gerar_serie_anual(df)

    X = serie[["Ano"]]
    y = serie["Valor FOB"]

    modelo = LinearRegression()

    modelo.fit(X, y)

    anos_futuros = pd.DataFrame({
        "Ano": [2026, 2027, 2028]
    })

    previsoes = modelo.predict(
        anos_futuros
    )

    forecast_df = anos_futuros.copy()

    forecast_df["Forecast FOB"] = previsoes

    return forecast_df

## grafico

def grafico_forecast(
    df_historico,
    forecast_df
):

    serie_historica = gerar_serie_anual(
        df_historico
    )

    fig = px.line(
        serie_historica,
        x="Ano",
        y="Valor FOB",
        markers=True,
        title="Forecast Histórico"
    )

    fig.add_scatter(
        x=forecast_df["Ano"],
        y=forecast_df["Forecast FOB"],
        mode="lines+markers",
        name="Forecast"
    )

    return fig

def grafico_media_movel(df):

    fig = px.line(
        df,
        x="Ano",
        y=[
            "Valor FOB",
            "Média Móvel"
        ],
        markers=True,
        title="Tendência com Média Móvel"
    )

    return fig