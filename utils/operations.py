def total_cif(df):

    return df["U$S CIF"].sum()


def total_fob_operacoes(df):

    return df["U$S FOB"].sum()


def frete_percentual(df):

    total_frete = df["Frete"].sum()

    total_fob = df["U$S FOB"].sum()

    if total_fob == 0:
        return 0

    return (
        total_frete
        / total_fob
    ) * 100


def preco_medio_kg(df):

    total_fob = df["U$S FOB"].sum()

    total_kg = df["Kgs. Líquidos"].sum()

    if total_kg == 0:
        return 0

    return total_fob / total_kg


def quantidade_importadores(df):

    return (
        df["Provável Importador"]
        .nunique()
    )


def quantidade_fornecedores(df):

    return (
        df["Provável Fornecedor"]
        .nunique()
    )