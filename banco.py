

import json
from pathlib import Path

import duckdb
import pandas as pd

ARQUIVO_JSON = Path("dados/brutos/clima_original.json")
ARQUIVO_CSV = Path("dados/tratados/clima_tratado.csv")
ARQUIVO_BANCO = Path("dados/observatorio.duckdb")

def carregar_json():
    if not ARQUIVO_JSON.exists():
        raise FileNotFoundError(
            "Arquivo JSON não encontrado. Execute coleta.py primeiro."
        )

    with open(ARQUIVO_JSON, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def tratar_dados(registro):
    dados = registro["api_response"]["daily"]

    df = pd.DataFrame({
        "cidade": registro["cidade"],
        "data": dados["time"],
        "temperatura_media_c": dados["temperature_2m_mean"],
        "temperatura_maxima_c": dados["temperature_2m_max"],
        "precipitacao_mm": dados["precipitation_sum"],
        "umidade_relativa_media_pct": dados["relative_humidity_2m_mean"],
        "umidade_relativa_minima_pct": dados["relative_humidity_2m_min"]
    })

    df["data"] = pd.to_datetime(df["data"], errors="coerce")

    colunas_numericas = [
        "temperatura_media_c",
        "temperatura_maxima_c",
        "precipitacao_mm",
        "umidade_relativa_media_pct",
        "umidade_relativa_minima_pct"
    ]

    for coluna in colunas_numericas:
        df[coluna] = pd.to_numeric(df[coluna], errors="coerce")

    if df["data"].isna().any():
        raise ValueError("Existem datas inválidas.")

    if df["data"].duplicated().any():
        raise ValueError("Existem datas duplicadas.")

    parametros = registro["parametros"]
    inicio = pd.Timestamp(parametros["start_date"])
    fim = pd.Timestamp(parametros["end_date"])

    datas_esperadas = pd.date_range(inicio, fim, freq="D")

    if len(datas_esperadas) != 30:
        raise ValueError("O período configurado não possui exatamente 30 dias.")

    datas_recebidas = df["data"].sort_values().reset_index(drop=True)

    if not datas_recebidas.equals(
        pd.Series(datas_esperadas, name="data")
    ):
        raise ValueError("A cobertura de datas está incompleta.")

    if (df["precipitacao_mm"].dropna() < 0).any():
        raise ValueError("Precipitação negativa encontrada.")

    for coluna in [
        "umidade_relativa_media_pct",
        "umidade_relativa_minima_pct"
    ]:
        valores = df[coluna].dropna()
        if ((valores < 0) | (valores > 100)).any():
            raise ValueError(f"Valores inválidos na coluna {coluna}.")

    print("\nResumo da qualidade dos dados:")
    print("Registros:", len(df))
    print("Datas duplicadas:", df["data"].duplicated().sum())
    print("\nValores ausentes:")
    print(df.isna().sum())

    return df


def salvar_csv(df):
    ARQUIVO_CSV.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(ARQUIVO_CSV, index=False, encoding="utf-8-sig")
    print(f"\nCSV tratado salvo em: {ARQUIVO_CSV}")


def salvar_duckdb(df):
    ARQUIVO_BANCO.parent.mkdir(parents=True, exist_ok=True)

    conexao = duckdb.connect(str(ARQUIVO_BANCO))

    try:
        conexao.execute("""
            CREATE TABLE IF NOT EXISTS clima_diario_novo (
                cidade VARCHAR NOT NULL,
                data DATE NOT NULL,
                temperatura_media_c DOUBLE,
                temperatura_maxima_c DOUBLE,
                precipitacao_mm DOUBLE CHECK (precipitacao_mm >= 0),
                umidade_relativa_media_pct DOUBLE
                    CHECK (umidade_relativa_media_pct BETWEEN 0 AND 100),
                umidade_relativa_minima_pct DOUBLE
                    CHECK (umidade_relativa_minima_pct BETWEEN 0 AND 100),
                PRIMARY KEY (cidade, data)
            )
        """)

        conexao.register("dados_temporarios", df)

        conexao.execute("""
            INSERT INTO clima_diario_novo
            SELECT
                cidade,
                CAST(data AS DATE),
                temperatura_media_c,
                temperatura_maxima_c,
                precipitacao_mm,
                umidade_relativa_media_pct,
                umidade_relativa_minima_pct
            FROM dados_temporarios
        """)

        conexao.unregister("dados_temporarios")

        conexao.execute("""
            DROP TABLE IF EXISTS clima_diario
        """)

        conexao.execute("""
            ALTER TABLE clima_diario_novo
            RENAME TO clima_diario
        """)

        total = conexao.execute("""
            SELECT COUNT(*) FROM clima_diario
        """).fetchone()[0]

        print(f"\nRegistros armazenados no DuckDB: {total}")

        estrutura = conexao.execute("""
            DESCRIBE clima_diario
        """).df()

        print("\nEstrutura atual da tabela:")
        print(estrutura.to_string(index=False))

    finally:
        conexao.close()


def main():
    registro = carregar_json()
    df = tratar_dados(registro)

    salvar_csv(df)
    salvar_duckdb(df)


if __name__ == "__main__":
    main()
