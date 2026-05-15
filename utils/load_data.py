import pandas as pd


def load_data():

    df = pd.read_excel(
        "database/exportacoes.xlsx"
    )

    anos = list(range(2015, 2027))

    dataframes = []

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

    for ano in anos:

        temp_df = pd.DataFrame({
            "Mês": df["Mês"],
            "Código NCM": df["Código NCM"],
            "Descrição NCM": df["Descrição NCM"],
            "País": df["Países"],
            "Ano": ano,
            "Valor FOB": df[f"{ano} - Valor US$ FOB"],
            "Quantidade": df[f"{ano} - Quantidade Estatística"]
        })

        dataframes.append(temp_df)

    final_df = pd.concat(
        dataframes,
        ignore_index=True
    )

    final_df["Valor FOB"] = (
        final_df["Valor FOB"]
        .fillna(0)
    )

    final_df["Quantidade"] = (
        final_df["Quantidade"]
        .fillna(0)
    )

    final_df["Preço Médio Kg"] = (
        final_df["Valor FOB"]
        / final_df["Quantidade"]
    )

    final_df["Preço Médio Kg"] = (
        final_df["Preço Médio Kg"]
        .fillna(0)
    )

    final_df["Ordem Mês"] = (
    final_df["Mês"]
    .map(ordem_meses)
)

    final_df = final_df.sort_values(
        ["Ano", "Ordem Mês"]
    )


    return final_df