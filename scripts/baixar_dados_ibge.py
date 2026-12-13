"""Baixa os dados de soja do IBGE.  Rode com:  python scripts/baixar_dados_ibge.py"""

from agrosense.dados.ibge import coletar

if __name__ == "__main__":
    coletar(nivel="uf")
    coletar(nivel="municipio")
