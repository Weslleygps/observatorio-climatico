
import duckdb
import pandas as pd
import streamlit as st

ARQUIVO_BANCO = "dados/observatorio.duckdb"
CIDADE = "Caçapava - SP"

st.set_page_config(
    page_title="Observatório Climático Local",
    page_icon="🌦️",
    layout="wide"
)

@st.cache_data
def carregar_dados():
    conexao = duckdb.connect(ARQUIVO_BANCO, read_only=True)

    try:
        df = conexao.execute("""
            SELECT
                data,
                temperatura_media_c,
                temperatura_maxima_c,
                precipitacao_mm,
                umidade_relativa_media_pct,
                umidade_relativa_minima_pct
            FROM clima_diario
            WHERE cidade = ?
            ORDER BY data
        """, [CIDADE]).df()
    finally:
        conexao.close()

    df["data"] = pd.to_datetime(df["data"])
    return df


st.title("🌦️ Observatório Climático Local")

st.markdown(
    """
    **Caçapava - SP**

    Monitoramento e análise de dados históricos de temperatura,
    precipitação e umidade relativa do ar.
    """
)

st.caption(
    "Período analisado: 20/10/2026 a 18/11/2026 | "
    "Fonte: Open-Meteo Historical Weather API"
)

try:
    dados = carregar_dados()

    if dados.empty:
        st.warning("Não existem dados disponíveis no banco.")
        st.stop()

    st.sidebar.header("Filtros")

    data_minima = dados["data"].min().date()
    data_maxima = dados["data"].max().date()

    periodo = st.sidebar.date_input(
        "Selecione o período",
        value=(data_minima, data_maxima),
        min_value=data_minima,
        max_value=data_maxima
    )

    if isinstance(periodo, (tuple, list)) and len(periodo) == 2:
        inicio, fim = periodo

        dados = dados[
            (dados["data"].dt.date >= inicio) &
            (dados["data"].dt.date <= fim)
        ]

    if dados.empty:
        st.warning("Não existem registros para o período selecionado.")
        st.stop()

    # Indicadores
    temperatura_media = dados["temperatura_media_c"].mean()
    temperatura_maxima = dados["temperatura_maxima_c"].max()
    precipitacao_total = dados["precipitacao_mm"].sum()
    umidade_media = dados["umidade_relativa_media_pct"].mean()
    umidade_minima = dados["umidade_relativa_minima_pct"].min()

    dias_chuva_1mm = (dados["precipitacao_mm"] >= 1).sum()
    dias_chuva_10mm = (dados["precipitacao_mm"] >= 10).sum()

    st.subheader("Indicadores do período")

    coluna1, coluna2, coluna3 = st.columns(3)

    coluna1.metric(
        "Temperatura média",
        f"{temperatura_media:.2f} °C"
    )

    coluna2.metric(
        "Maior temperatura máxima",
        f"{temperatura_maxima:.1f} °C"
    )

    coluna3.metric(
        "Precipitação acumulada",
        f"{precipitacao_total:.1f} mm"
    )

    coluna4, coluna5, coluna6 = st.columns(3)

    coluna4.metric(
        "Umidade média",
        f"{umidade_media:.2f}%"
    )

    coluna5.metric(
        "Menor umidade mínima",
        f"{umidade_minima:.1f}%"
    )

    coluna6.metric(
        "Dias com chuva ≥ 1 mm",
        f"{dias_chuva_1mm}"
    )

    st.divider()

    # Gráfico de temperatura
    st.subheader("Temperatura ao longo do período")

    grafico_temperatura = dados.set_index("data")[
        ["temperatura_media_c", "temperatura_maxima_c"]
    ]

    st.line_chart(grafico_temperatura)

    st.caption(
        "Comparação entre a temperatura média e a temperatura "
        "máxima diária, em graus Celsius."
    )

    # Gráfico de precipitação
    st.subheader("Precipitação diária")

    grafico_chuva = dados.set_index("data")[["precipitacao_mm"]]

    st.bar_chart(grafico_chuva)

    st.caption(
        "Volume de chuva acumulado em cada dia, em milímetros."
    )

    # Gráfico de umidade
    st.subheader("Umidade relativa do ar")

    grafico_umidade = dados.set_index("data")[
        [
            "umidade_relativa_media_pct",
            "umidade_relativa_minima_pct"
        ]
    ]

    st.line_chart(grafico_umidade)

    st.caption(
        "Evolução da umidade relativa média e mínima diária, em porcentagem."
    )

    # Comparação de dias chuvosos e secos
    st.subheader("Comparação entre dias chuvosos e secos")

    dados["classificacao"] = dados["precipitacao_mm"].apply(
        lambda valor: "Dia chuvoso" if valor >= 1 else "Dia seco"
    )

    comparacao = dados.groupby("classificacao").agg(
        quantidade_dias=("data", "count"),
        temperatura_maxima_media_c=("temperatura_maxima_c", "mean"),
        umidade_media_pct=("umidade_relativa_media_pct", "mean")
    ).reset_index()

    comparacao["temperatura_maxima_media_c"] = (
        comparacao["temperatura_maxima_media_c"].round(2)
    )

    comparacao["umidade_media_pct"] = (
        comparacao["umidade_media_pct"].round(2)
    )

    st.dataframe(comparacao, width="stretch")

    st.divider()

    # Dados detalhados
    st.subheader("Dados climáticos diários")

    st.dataframe(
        dados.drop(columns=["classificacao"], errors="ignore"),
        width="stretch",
        hide_index=True
    )

    st.caption(
        "Fonte: Open-Meteo Historical Weather API. "
        "Os dados são estimativas históricas de modelo meteorológico, "
        "não medições diretas de uma estação local."
    )

except Exception as erro:
    st.error(f"Não foi possível carregar o dashboard: {erro}")
    st.info(
        "Verifique se o banco foi criado executando primeiro "
        "coleta.py e banco.py."
    )