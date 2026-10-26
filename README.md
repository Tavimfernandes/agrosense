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

| Aula | Entrega |
|---|---|
| 1 | Estrutura do projeto + app Streamlit base |
| 2 | Coleta de dados do IBGE (SIDRA) e página de exploração |
| 3 | Dados climáticos e feature engineering |
| 4 | Modelo de produtividade + SHAP + MLflow |
| 5 | NDVI via satélite + mapa interativo |
| 6 | Agrônomo virtual (LLM + RAG + tools) |
| 7 | Testes, Docker, CI e deploy |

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
