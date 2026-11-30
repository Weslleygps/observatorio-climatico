
-- OBSERVATORIO CLIMATICO LOCAL
-- Cidade: Cacapava - SP
-- Periodo: 20/10/2026 a 18/11/2026

-- CONSULTA 1
-- Indicadores gerais do periodo.
SELECT
    ROUND(AVG(temperatura_media_c), 2) AS temperatura_media_periodo,
    ROUND(MAX(temperatura_maxima_c), 2) AS maior_temperatura_maxima,
    ROUND(SUM(precipitacao_mm), 2) AS precipitacao_total_mm,
    ROUND(AVG(umidade_relativa_media_pct), 2) AS umidade_media_pct,
    ROUND(MIN(umidade_relativa_minima_pct), 2) AS menor_umidade_minima_pct
FROM clima_diario
WHERE cidade = 'Caçapava - SP';


-- CONSULTA 2
-- Quantidade de dias com chuva igual ou superior a 1 mm e 10 mm.
SELECT
    COUNT(*) FILTER (WHERE precipitacao_mm >= 1) AS dias_chuva_1mm,
    COUNT(*) FILTER (WHERE precipitacao_mm >= 10) AS dias_chuva_10mm,
    COUNT(*) FILTER (WHERE precipitacao_mm = 0) AS dias_sem_chuva
FROM clima_diario
WHERE cidade = 'Caçapava - SP';


-- CONSULTA 3
-- Cinco dias com maior temperatura maxima.
SELECT
    data,
    temperatura_maxima_c
FROM clima_diario
WHERE cidade = 'Caçapava - SP'
ORDER BY temperatura_maxima_c DESC
LIMIT 5;


-- CONSULTA 4
-- Cinco dias com maior precipitacao.
SELECT
    data,
    precipitacao_mm
FROM clima_diario
WHERE cidade = 'Caçapava - SP'
ORDER BY precipitacao_mm DESC
LIMIT 5;


-- CONSULTA 5
-- Comparacao entre dias chuvosos e dias secos.
-- Considera-se chuvoso o dia com precipitacao >= 1 mm.
SELECT
    CASE
        WHEN precipitacao_mm >= 1 THEN 'Dia chuvoso'
        ELSE 'Dia seco'
    END AS classificacao,
    COUNT(*) AS quantidade_dias,
    ROUND(AVG(temperatura_maxima_c), 2) AS temperatura_maxima_media,
    ROUND(AVG(umidade_relativa_media_pct), 2) AS umidade_media
FROM clima_diario
WHERE cidade = 'Caçapava - SP'
GROUP BY classificacao
ORDER BY classificacao;


-- CONSULTA 6
-- Evolucao diaria da umidade relativa.
SELECT
    data,
    umidade_relativa_media_pct,
    umidade_relativa_minima_pct
FROM clima_diario
WHERE cidade = 'Caçapava - SP'
ORDER BY data;
