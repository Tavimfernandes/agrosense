import pandas as pd
import streamlit as st

from agrosense.dados.ibge import arquivo_processado
from agrosense.utils import calcular_rendimento, formatar_numero_br, kg_ha_para_sacas_ha

st.title("Exploração de dados")
st.caption("Soja no Centro-Oeste — Produção Agrícola Municipal (IBGE/PAM)")


# O Streamlit roda o script inteiro a cada clique (Aula 1, pergunta 1).
# @st.cache_data guarda o resultado: o arquivo só é lido de novo se o argumento mudar.
@st.cache_data
def carregar(nivel: str) -> pd.DataFrame:
    return pd.read_parquet(arquivo_processado(nivel))


if not arquivo_processado("uf").exists():
    st.warning("Os dados ainda não foram baixados. No terminal, rode:")
    st.code("python scripts/baixar_dados_ibge.py", language="powershell")
    st.stop()  # interrompe a página aqui

df = carregar("uf")

# ---------------- Filtros (barra lateral) ----------------
st.sidebar.header("Filtros")
todos_estados = sorted(df["local"].unique())
estados = st.sidebar.multiselect("Estados", todos_estados, default=todos_estados)

ano_min, ano_max = int(df["ano"].min()), int(df["ano"].max())
inicio, fim = st.sidebar.slider("Período", ano_min, ano_max, (ano_min, ano_max))

filtrado = df[df["local"].isin(estados) & df["ano"].between(inicio, fim)]

if filtrado.empty:
    st.info("Selecione ao menos um estado.")
    st.stop()

# ---------------- Indicadores do último ano do período ----------------
ultimo_ano = filtrado[filtrado["ano"] == fim]
area_total = ultimo_ano["area_colhida_ha"].sum()
producao_total = ultimo_ano["producao_t"].sum()

st.subheader(f"Safra {fim}")
k1, k2, k3 = st.columns(3)
k1.metric("Área colhida", f"{formatar_numero_br(area_total / 1e6, 1)} mi ha")
k2.metric("Produção", f"{formatar_numero_br(producao_total / 1e6, 1)} mi t")
try:
    # Reaproveitando as funções da Aula 1!
    produtividade = kg_ha_para_sacas_ha(calcular_rendimento(producao_total, area_total))
    k3.metric("Produtividade média", f"{formatar_numero_br(produtividade, 1)} sc/ha")
except (ValueError, NotImplementedError):
    k3.metric("Produtividade média", "—")

# ---------------- Gráfico de linha ----------------
st.subheader("Evolução da produtividade (sacas/ha)")
# pivot: anos nas linhas, um estado por coluna  ->  uma linha do gráfico por estado
serie = filtrado.pivot(index="ano", columns="local", values="rendimento_sc_ha")
st.line_chart(serie, x_label="Ano", y_label="sacas/ha")

# ---------------- Exercício 3 ----------------
st.subheader(f"Produção por estado em {fim}")
# TODO (Exercício 3 — Aula 2): gráfico de barras com a produção de cada estado no último ano.
st.info("Exercício 3 da Aula 2 pendente — veja docs/aulas/aula-02.md")

# ---------------- Tabela ----------------
with st.expander("Ver dados"):
    st.dataframe(filtrado, hide_index=True)
