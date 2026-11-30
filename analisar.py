

import duckdb

ARQUIVO_BANCO = "dados/observatorio.duckdb"
CIDADE = "Caçapava - SP"

def executar_consulta(conexao, titulo, sql):
    print(f"\n{'=' * 65}")
    print(titulo)
    print("=" * 65)

    resultado = conexao.execute(sql, [CIDADE]).df()

    if resultado.empty:
        print("Nenhum resultado encontrado.")
    else:
        print(resultado.to_string(index=False))


def main():
    conexao = duckdb.connect(ARQUIVO_BANCO, read_only=True)

    try:
        executar_consulta(
            conexao,
            "1. INDICADORES GERAIS DO PERÍODO",
            """
            SELECT
                ROUND(AVG(temperatura_media_c), 2) AS temperatura_media_c,
                ROUND(MAX(temperatura_maxima_c), 2) AS maior_temperatura_maxima_c,
                ROUND(SUM(precipitacao_mm), 2) AS precipitacao_total_mm,
                ROUND(AVG(umidade_relativa_media_pct), 2) AS umidade_media_pct,
                ROUND(MIN(umidade_relativa_minima_pct), 2) AS menor_umidade_minima_pct
            FROM clima_diario
            WHERE cidade = ?
            """
        )

        executar_consulta(
            conexao,
            "2. FREQUÊNCIA DE DIAS CHUVOSOS",
            """
            SELECT
                COUNT(*) FILTER (WHERE precipitacao_mm >= 1) AS dias_com_chuva_1mm,
                COUNT(*) FILTER (WHERE precipitacao_mm >= 10) AS dias_com_chuva_10mm,
                COUNT(*) FILTER (WHERE precipitacao_mm = 0) AS dias_sem_chuva
            FROM clima_diario
            WHERE cidade = ?
            """
        )

        executar_consulta(
            conexao,
            "3. CINCO DIAS COM MAIOR TEMPERATURA MÁXIMA",
            """
            SELECT data, temperatura_maxima_c
            FROM clima_diario
            WHERE cidade = ?
            ORDER BY temperatura_maxima_c DESC
            LIMIT 5
            """
        )

        executar_consulta(
            conexao,
            "4. CINCO DIAS COM MAIOR PRECIPITAÇÃO",
            """
            SELECT data, precipitacao_mm
            FROM clima_diario
            WHERE cidade = ?
            ORDER BY precipitacao_mm DESC
            LIMIT 5
            """
        )

        executar_consulta(
            conexao,
            "5. COMPARAÇÃO ENTRE DIAS CHUVOSOS E SECOS",
            """
            SELECT
                CASE
                    WHEN precipitacao_mm >= 1 THEN 'Dia chuvoso'
                    ELSE 'Dia seco'
                END AS classificacao,
                COUNT(*) AS quantidade_dias,
                ROUND(AVG(temperatura_maxima_c), 2) AS temperatura_maxima_media_c,
                ROUND(AVG(umidade_relativa_media_pct), 2) AS umidade_media_pct
            FROM clima_diario
            WHERE cidade = ?
            GROUP BY classificacao
            ORDER BY classificacao
            """
        )

        executar_consulta(
            conexao,
            "6. EVOLUÇÃO DIÁRIA DA UMIDADE",
            """
            SELECT
                data,
                umidade_relativa_media_pct,
                umidade_relativa_minima_pct
            FROM clima_diario
            WHERE cidade = ?
            ORDER BY data
            """
        )

    finally:
        conexao.close()


if __name__ == "__main__":
    main()
