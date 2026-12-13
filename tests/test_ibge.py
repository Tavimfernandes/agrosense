"""Testes da limpeza dos dados do IBGE.

Não chamamos a API de verdade nos testes: seria lento e dependeria da internet.
Em vez disso, criamos uma "amostra falsa" (fixture) no MESMO formato que a API devolve.
"""

import pandas as pd
import pytest

from agrosense.dados.ibge import (
    adicionar_sacas_ha,
    converter_valores,
    limpar_pam,
    montar_url_pam,
    pivotar,
    renomear_colunas,
)


def registro(uf_cod, uf_nome, var, ano, valor):
    """Cria um registro igual aos que a API do SIDRA devolve."""
    return {
        "NC": "3", "NN": "Unidade da Federação", "MC": "0", "MN": "",
        "V": valor, "D1C": uf_cod, "D1N": uf_nome, "D2C": var, "D2N": "",
        "D3C": ano, "D3N": ano, "D4C": "2713", "D4N": "Soja (em grão)",
    }


@pytest.fixture
def dados_brutos():
    """Mato Grosso em 2023 (valores redondos para facilitar as contas) + um caso com '...'."""
    return pd.DataFrame([
        registro("51", "Mato Grosso", "109", "2023", "12000000"),
        registro("51", "Mato Grosso", "216", "2023", "12000000"),
        registro("51", "Mato Grosso", "214", "2023", "43200000"),
        registro("51", "Mato Grosso", "112", "2023", "3600"),
        registro("53", "Distrito Federal", "109", "2023", "-"),
        registro("53", "Distrito Federal", "216", "2023", "-"),
        registro("53", "Distrito Federal", "214", "2023", "-"),
        registro("53", "Distrito Federal", "112", "2023", "..."),
    ])


# ---------- URL (pronto) ----------

def test_url_nivel_uf():
    url = montar_url_pam("uf", 5)
    assert "/t/1612/n3/50,51,52,53/" in url
    assert url.endswith("/p/last%205/c81/2713")


def test_url_nivel_invalido():
    with pytest.raises(ValueError):
        montar_url_pam("pais")


# ---------- renomear_colunas (exemplo pronto) ----------

def test_renomear_colunas(dados_brutos):
    df = renomear_colunas(dados_brutos)
    assert list(df.columns) == ["cod_local", "local", "cod_variavel", "ano", "valor"]


# ---------- Exercício 1: converter_valores ----------

def test_converter_valores_numeros(dados_brutos):
    df = converter_valores(renomear_colunas(dados_brutos))
    assert df["valor"].iloc[0] == 12_000_000


def test_converter_traco_vira_zero(dados_brutos):
    df = converter_valores(renomear_colunas(dados_brutos))
    # linha 4 = DF, área plantada = "-"
    assert df["valor"].iloc[4] == 0


def test_converter_reticencias_vira_vazio(dados_brutos):
    df = converter_valores(renomear_colunas(dados_brutos))
    # linha 7 = DF, rendimento = "..."
    assert pd.isna(df["valor"].iloc[7])


def test_converter_ano_vira_inteiro(dados_brutos):
    df = converter_valores(renomear_colunas(dados_brutos))
    assert df["ano"].iloc[0] == 2023


# ---------- Exercício 2: adicionar_sacas_ha ----------

def test_adicionar_sacas_ha():
    df = pd.DataFrame({"rendimento_kg_ha": [3600, 1800]})
    resultado = adicionar_sacas_ha(df)
    assert list(resultado["rendimento_sc_ha"]) == pytest.approx([60, 30])


def test_adicionar_sacas_nao_altera_original():
    df = pd.DataFrame({"rendimento_kg_ha": [3600]})
    adicionar_sacas_ha(df)
    assert "rendimento_sc_ha" not in df.columns


# ---------- Fluxo completo (passa quando os exercícios 1 e 2 estiverem prontos) ----------

def test_limpar_pam_completo(dados_brutos):
    df = limpar_pam(dados_brutos)
    mt = df[df["local"] == "Mato Grosso"].iloc[0]
    assert len(df) == 2                         # uma linha por UF/ano
    assert mt["producao_t"] == 43_200_000
    assert mt["rendimento_sc_ha"] == pytest.approx(60)
