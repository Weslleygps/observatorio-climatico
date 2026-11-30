

# Observatório Climático Local

Projeto Integrador Extensionista 2 – Ciência de Dados
Universidade de Marília (UNIMAR)

## Integrante

- Weslley Gonçalves Pinheiro Soares

## Público-alvo

Estudantes e professores da comunidade escolar de Caçapava (SP).

## Objetivo

Analisar o comportamento histórico da temperatura, precipitação e umidade relativa do ar em Caçapava-SP, contribuindo para o planejamento de atividades ao ar livre e para a conscientização sobre o clima local.

## Fonte dos dados

Open-Meteo Historical Weather API:

https://open-meteo.com/en/docs/historical-weather-api

Os dados são históricos e provenientes de modelos meteorológicos. Portanto, representam estimativas para as coordenadas selecionadas, não medições diretas de uma estação meteorológica local.

## Localização e período

- Município: Caçapava – SP.
- Latitude: -23.10.
- Longitude: -45.71.
- Fuso horário: America/Sao_Paulo.
- Período analisado: 20/10/2026 a 18/11/2026.
- Total: 30 registros diários.

## Variáveis analisadas

- Temperatura média diária (°C).
- Temperatura máxima diária (°C).
- Precipitação diária acumulada (mm).
- Umidade relativa média diária (%).
- Umidade relativa mínima diária (%).

## Tecnologias utilizadas

- Python.
- Requests.
- pandas.
- DuckDB.
- SQL.
- Streamlit.
- Git e GitHub.

## Estrutura do projeto

```text
observatorio-climatico/
├── coleta.py
├── banco.py
├── analisar.py
├── app.py
├── consultas.sql
├── requirements.txt
├── README.md
├── .gitignore
├── dados/
│   ├── brutos/
│   ├── tratados/
│   └── observatorio.duckdb
└── docs/
    └── escopo-1/
        ├── AE1/
        └── AE2-2/
            ├── AE2_Observatorio_Climatico_Local.docx
            ├── diagrama_fluxo_ae2.png
            └── wireframe_dashboard_ae2.png
```

## Preparação do ambiente

Clone o repositório:

```bash
git clone https://github.com/Weslleygps/observatorio-climatico.git
cd observatorio-climatico
```

Crie o ambiente virtual:

```bash
python -m venv .venv
```

Ative no Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## Execução do projeto

Execute os arquivos na seguinte ordem:

### 1. Coleta dos dados

```bash
python coleta.py
```

Os dados são obtidos da API Open-Meteo e armazenados em formato JSON na pasta `dados/brutos/`.

### 2. Tratamento e armazenamento

```bash
python banco.py
```

Os dados são tratados com pandas, validados e armazenados em:

- CSV: `dados/tratados/clima_tratado.csv`.
- DuckDB: `dados/observatorio.duckdb`.

### 3. Análise dos dados

```bash
python analisar.py
```

Executa consultas SQL para apresentar os indicadores e comparações climáticas do período.

### 4. Dashboard interativo

```bash
streamlit run app.py
```

O dashboard apresenta os indicadores e gráficos climáticos em uma interface interativa.

## Indicadores e análises

O projeto apresenta:

- Temperatura média do período.
- Maior temperatura máxima diária.
- Precipitação acumulada.
- Umidade relativa média.
- Menor umidade relativa mínima diária.
- Quantidade de dias com precipitação igual ou superior a 1 mm.
- Quantidade de dias com precipitação igual ou superior a 10 mm.
- Quantidade de dias sem precipitação.
- Comparação entre dias chuvosos e secos.

Para a comparação, considera-se chuvoso o dia com precipitação igual ou superior a 1 mm. Esse é um critério de análise adotado no projeto, não um alerta meteorológico oficial.

## Dashboard

O dashboard desenvolvido com Streamlit apresenta:

- Indicadores climáticos do período.
- Filtro por intervalo de datas.
- Gráfico de temperatura média e máxima.
- Gráfico de precipitação diária.
- Gráfico de umidade relativa média e mínima.
- Comparação entre dias chuvosos e secos.
- Tabela com os registros diários.

## Limitações

Os dados são provenientes de modelos meteorológicos históricos da Open-Meteo e representam estimativas para as coordenadas selecionadas.

Os resultados não devem ser interpretados como medições diretas de uma estação meteorológica local.

A análise descreve exclusivamente o período selecionado e não constitui previsão meteorológica.

Os critérios de classificação de dias chuvosos são utilizados para fins de análise e não substituem orientações de órgãos oficiais de meteorologia e Defesa Civil.

## Documentação da AE2

Os documentos, o diagrama do fluxo e o wireframe do dashboard estão disponíveis em:

`docs/escopo-1/AE2-2/`

## Status do projeto

- [x] Ambiente configurado.
- [x] Coleta de dados.
- [x] Tratamento e validação.
- [x] Armazenamento em DuckDB.
- [x] Consultas SQL e indicadores.
- [x] Relatório técnico da AE1.
- [x] Planejamento técnico da AE2.
- [x] Dashboard desenvolvido em Streamlit.
- [x] Gráficos e indicadores implementados.
- [x] Documentação técnica atualizada.
