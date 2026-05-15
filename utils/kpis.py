def total_fob(df):

    return df["Valor FOB"].sum()


def total_quantidade(df):

    return df["Quantidade"].sum()


def preco_medio(df):

    quantidade = df["Quantidade"].sum()

    if quantidade == 0:
        return 0

    return (
        df["Valor FOB"].sum()
        / quantidade
    )


def total_registros(df):

    return len(df)

def crescimento_yoy(df):

    anos = sorted(df["Ano"].unique())

    if len(anos) < 2:
        return 0

    ultimo_ano = anos[-1]
    penultimo_ano = anos[-2]

    valor_atual = (
        df[df["Ano"] == ultimo_ano]
        ["Valor FOB"]
        .sum()
    )

    valor_anterior = (
        df[df["Ano"] == penultimo_ano]
        ["Valor FOB"]
        .sum()
    )

    if valor_anterior == 0:
        return 0

    crescimento = (
        (valor_atual - valor_anterior)
        / valor_anterior
    ) * 100

    return crescimento

def eficiencia_2026(df_historico, df_2026):

    df_2026_validos = (
        df_2026[df_2026["Valor FOB"] > 0]
    )

    meses_com_dados = (
        df_2026_validos["Mês"]
        .unique()
    )

    historico = df_historico[
        df_historico["Mês"].isin(
            meses_com_dados
        )
    ]

    media_historica = (
        historico["Valor FOB"]
        .sum()
        / historico["Ano"].nunique()
    )

    realizado_2026 = (
        df_2026_validos["Valor FOB"]
        .sum()
    )

    if media_historica == 0:
        return 0

    eficiencia = (
        realizado_2026
        / media_historica
    ) * 100

    return eficiencia

def meses_com_dados(df_2026):

    return (
        df_2026[df_2026["Valor FOB"] > 0]
        ["Mês"]
        .nunique()
    )

def projecao_anual_2026(df_2026):

    df_validos = (
        df_2026[df_2026["Valor FOB"] > 0]
    )

    total_atual = (
        df_validos["Valor FOB"]
        .sum()
    )

    meses_fechados = (
        df_validos["Mês"]
        .nunique()
    )

    if meses_fechados == 0:
        return 0

    projecao = (
        total_atual
        / meses_fechados
    ) * 12

    return projecao

def performance_projetada_2026(
    df_historico,
    df_2026
):

    projecao = projecao_anual_2026(
        df_2026
    )

    media_historica = (
        df_historico
        .groupby("Ano")["Valor FOB"]
        .sum()
        .mean()
    )

    if media_historica == 0:
        return 0

    performance = (
        projecao
        / media_historica
    ) * 100

    return performance

def aderencia_forecast(
    df_historico,
    df_2026,
    forecast_df
):

    forecast_2026 = (
        forecast_df[
            forecast_df["Ano"] == 2026
        ]["Forecast FOB"]
        .iloc[0]
    )

    meses_com_dados = (
        df_2026[df_2026["Valor FOB"] > 0]
        ["Mês"]
        .unique()
    )

    historico_meses = df_historico[
        df_historico["Mês"]
        .isin(meses_com_dados)
    ]

    percentual_historico = (
        historico_meses["Valor FOB"].sum()
        /
        df_historico["Valor FOB"].sum()
    )

    esperado_2026 = (
        forecast_2026
        * percentual_historico
    )

    realizado_2026 = (
        df_2026["Valor FOB"].sum()
    )

    if esperado_2026 == 0:
        return 0

    aderencia = (
        realizado_2026
        / esperado_2026
    ) * 100

    return aderencia