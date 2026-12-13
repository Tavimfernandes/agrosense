# AgroSense

Previsão de produtividade de **soja no Centro-Oeste** combinando dados públicos (IBGE, INMET),
imagens de satélite (Sentinel-2) e um assistente de IA com RAG.

> Projeto de estudo construído em aulas — veja `docs/aulas/`.

## Como rodar (Windows / PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -e .
pytest
streamlit run app/main.py
```

## Roteiro

| Aula | Entrega | Competências |
|---|---|---|
| 1 ✅ | Estrutura do projeto + app Streamlit base | Python, testes (pytest), Git |
| 2 | Dados de produtividade do IBGE + página de exploração | APIs, pandas, cache no Streamlit |
| 3 | Clima do INMET em **PySpark no Databricks** (bronze → silver → gold) | PySpark, Databricks, big data |
| 4 | Análise exploratória e engenharia de atributos | NumPy, pandas, Matplotlib |
| 5 | Modelo de produtividade (supervisionado) + SHAP + MLflow | scikit-learn, LightGBM, **Spark MLlib** |
| 6 | Zonas produtivas: agrupamento de municípios (não supervisionado) | K-means, PCA |
| 7 | Painel de indicadores e previsão da safra (KPIs) | séries temporais, previsão |
| 8 | NDVI via satélite + mapa interativo | sensoriamento remoto, geoprocessamento |
| 9 | Agrônomo virtual: RAG + agente com *tools* | IA generativa, IA agêntica, dados não estruturados |
| 10 | Testes, Docker, CI e deploy | MLOps, engenharia de software |

**Trilha paralela (fora do app):** SAS — reproduzir uma análise do projeto no SAS OnDemand for Academics.

## Estrutura

```
app/            # interface Streamlit (só tela, sem regra de negócio)
  main.py       # ponto de entrada e navegação
  views/        # uma página por arquivo
src/agrosense/  # lógica do projeto (dados, modelos, IA) — testável
tests/          # testes automatizados (pytest)
data/           # raw = como baixado; processed = limpo
notebooks/      # exploração
docs/aulas/     # material das aulas
```
