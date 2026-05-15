def gerar_insights(df):

    insights = []

    total = df["Valor FOB"].sum()

    if total > 100000:
        insights.append(
            "Volume elevado de exportações."
        )

    if df["Valor FOB"].mean() < 5000:
        insights.append(
            "Média mensal relativamente baixa."
        )

    return insights