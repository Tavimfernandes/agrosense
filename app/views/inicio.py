import streamlit as st

from agrosense.config import CULTURA, UFS_CENTRO_OESTE
from agrosense.utils import calcular_rendimento, formatar_numero_br, kg_ha_para_sacas_ha, receita_por_hectare

st.title("AgroSense")
st.caption(
    f"Previsão de produtividade de {CULTURA.lower()} no Centro-Oeste "
    "com dados públicos, imagens de satélite e IA."
)

col1, col2, col3 = st.columns(3)
col1.metric("Cultura", CULTURA)
col2.metric("Unidades da federação", len(UFS_CENTRO_OESTE))
col3.metric("Fontes de dados", "IBGE · INMET · Sentinel-2")

st.divider()

st.subheader("Calculadora de rendimento")
st.write("Informe a produção e a área colhida para calcular o rendimento médio.")

c1, c2, c3 = st.columns(3)
producao = c1.number_input("Produção (toneladas)", min_value=0.0, value=3600.0, step=100.0)
area = c2.number_input("Área colhida (hectares)", min_value=0.0, value=1000.0, step=100.0)
preco = c3.number_input("Preço da saca (R$)", min_value=0.0, value=120.0, step=5.0)

try:
    rendimento = calcular_rendimento(producao, area)
    sacas = kg_ha_para_sacas_ha(rendimento)
    receita = receita_por_hectare(sacas, preco)
except NotImplementedError as erro:
    st.info(f"{erro}. Implemente em `src/agrosense/utils.py` e recarregue a página.")
except ValueError as erro:
    st.error(str(erro))
else:
    m1, m2, m3 = st.columns(3)
    m1.metric("Rendimento", f"{formatar_numero_br(rendimento)} kg/ha")
    m2.metric("Rendimento", f"{formatar_numero_br(sacas, 1)} sc/ha")
    m3.metric("Receita estimada", f"R$ {formatar_numero_br(receita, 2)}/ha")
