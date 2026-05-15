import pandas as pd
import os


colunas_remover = [
    "Despacho",
    "Item",
    "Data Canc.",
    "RUC",
    "Email",
    "Fatura",
    "Conhecimento",
    "Direito",
    "ISC",
    "Serviço",
    "Renda",
    "IVA",
    "Total",
    "Despachante",
    "Endereço",
    "Estado Operação",
    "Acordo",
    "Descrição  Tarifária",
    "Descrição",
    "RUC.1",
    "Email.1"
]


def load_operacoes():

    pasta = "./database/operations"

    arquivos = [
        arq
        for arq in os.listdir(pasta)
        if arq.endswith(".xlsx")
    ]

    dfs = []

    for arquivo in arquivos:

        caminho = os.path.join(
            pasta,
            arquivo
        )

        df = pd.read_excel(caminho)

        # remover colunas
        colunas_existentes = [
            col
            for col in colunas_remover
            if col in df.columns
        ]

        df = df.drop(
            columns=colunas_existentes
        )

        # ano do arquivo
        ano = arquivo[:4]

        df["Ano"] = int(ano)

        dfs.append(df)

    df_final = pd.concat(
        dfs,
        ignore_index=True
    )

    return df_final