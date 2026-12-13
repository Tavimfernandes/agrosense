"""Dados de produtividade agrícola do IBGE.

Fonte: Produção Agrícola Municipal (PAM), tabela 1612 do SIDRA.
Documentação da API: https://apisidra.ibge.gov.br/

Fluxo deste módulo (cada etapa é uma função pequena e testável):

    montar_url_pam  ->  baixar_pam  ->  limpar_pam  ->  salvar
                                          |
                                          +-- renomear_colunas     (exemplo pronto)
                                          +-- converter_valores    (Exercício 1)
                                          +-- pivotar              (pronto, com explicação)
                                          +-- adicionar_sacas_ha   (Exercício 2)
"""

from pathlib import Path

import pandas as pd
import requests

from agrosense.config import CODIGOS_UF_CENTRO_OESTE, DIR_PROCESSADOS, DIR_RAW
from agrosense.utils import kg_ha_para_sacas_ha

URL_BASE_SIDRA = "https://apisidra.ibge.gov.br/values"
TABELA_PAM = 1612          # Área plantada, colhida, produção e rendimento das lavouras temporárias
CODIGO_SOJA = 2713         # "Soja (em grão)" dentro da classificação 81 (produto)

# Código da variável no SIDRA  ->  nome da coluna no nosso projeto
VARIAVEIS_PAM = {
    "109": "area_plantada_ha",
    "216": "area_colhida_ha",
    "214": "producao_t",
    "112": "rendimento_kg_ha",
}

# Nível territorial no SIDRA: n3 = Unidade da Federação, n6 = Município
NIVEIS = {"uf": "n3", "municipio": "n6"}


# ---------------------------------------------------------------------------
# 1. Montar a URL e baixar
# ---------------------------------------------------------------------------

def montar_url_pam(nivel: str = "uf", ultimos_anos: int = 20) -> str:
    """Monta a URL da API do SIDRA para a soja no Centro-Oeste.

    Exemplo de URL gerada (nível UF):
    .../t/1612/n3/50,51,52,53/v/109,216,214,112/p/last%2020/c81/2713
    """
    if nivel not in NIVEIS:
        raise ValueError(f"Nível inválido: {nivel}. Use um destes: {list(NIVEIS)}")

    ufs = ",".join(CODIGOS_UF_CENTRO_OESTE.values())       # "50,51,52,53"
    variaveis = ",".join(VARIAVEIS_PAM)                     # "109,216,214,112"

    if nivel == "uf":
        territorio = f"n3/{ufs}"
    else:
        # "todos os municípios (n6) que estão dentro (in) destas UFs (n3)"
        territorio = f"n6/in%20n3%20{ufs}"

    return (
        f"{URL_BASE_SIDRA}/t/{TABELA_PAM}/{territorio}"
        f"/v/{variaveis}/p/last%20{ultimos_anos}/c81/{CODIGO_SOJA}"
    )


def baixar_pam(url: str) -> pd.DataFrame:
    """Faz a requisição à API e devolve os dados brutos como DataFrame."""
    resposta = requests.get(url, timeout=120)
    resposta.raise_for_status()          # se a API devolver erro (404, 500...), para aqui
    registros = resposta.json()
    # O primeiro item da lista é um "cabeçalho" que explica as colunas; descartamos.
    return pd.DataFrame(registros[1:])


# ---------------------------------------------------------------------------
# 2. Limpar
# ---------------------------------------------------------------------------

def renomear_colunas(df: pd.DataFrame) -> pd.DataFrame:
    """EXEMPLO PRONTO — seleciona as colunas úteis e dá nomes legíveis.

    A API devolve nomes como "D1C", "D2C", "V". Ninguém entende isso daqui a 1 mês.
    """
    colunas = {
        "D1C": "cod_local",
        "D1N": "local",
        "D2C": "cod_variavel",
        "D3N": "ano",
        "V": "valor",
    }
    # df[lista] seleciona colunas;  .rename troca os nomes;  .copy evita alterar o original
    return df[list(colunas)].rename(columns=colunas).copy()


def converter_valores(df: pd.DataFrame) -> pd.DataFrame:
    """Converte a coluna "valor" (texto) e a coluna "ano" (texto) para número.

    Símbolos especiais do IBGE que aparecem no lugar de números:
        "-"    -> zero absoluto (não houve plantio)     => deve virar 0
        "..."  -> dado não disponível                   => deve virar vazio (NaN)
        "X"    -> dado omitido por sigilo               => deve virar vazio (NaN)
    """
    df = df.copy()
    # TODO (Exercício 1 — Aula 2). Veja o exemplo resolvido no material da aula.
    #   1. Na coluna "valor", troque "-" por "0"            -> .replace(...)
    #   2. Converta "valor" para número; o que não for número vira NaN
    #                                                       -> pd.to_numeric(..., errors="coerce")
    #   3. Converta "ano" para inteiro                     -> .astype(int)
    raise NotImplementedError("Exercício 1 da Aula 2 pendente")


def pivotar(df: pd.DataFrame) -> pd.DataFrame:
    """Transforma o formato "longo" (uma linha por variável) em "largo" (uma coluna por variável).

    ANTES (longo):                         DEPOIS (largo):
    local  ano   cod_variavel  valor       local  ano   area_plantada_ha  producao_t ...
    MT     2023  109           12.000      MT     2023  12.000            45.000     ...
    MT     2023  214           45.000
    """
    largo = df.pivot_table(
        index=["cod_local", "local", "ano"],   # o que identifica cada linha final
        columns="cod_variavel",                # cada valor diferente daqui vira uma coluna
        values="valor",                        # o que preenche as células
        aggfunc="first",                       # se houver repetição, pega o primeiro
    )
    largo = largo.rename(columns=VARIAVEIS_PAM).reset_index()
    largo.columns.name = None                  # remove um "título" que o pivot deixa nas colunas
    return largo


def adicionar_sacas_ha(df: pd.DataFrame) -> pd.DataFrame:
    """Cria a coluna "rendimento_sc_ha" a partir de "rendimento_kg_ha"."""
    df = df.copy()
    # TODO (Exercício 2 — Aula 2)
    #   Reaproveite a função kg_ha_para_sacas_ha da Aula 1 (já importada lá em cima).
    #   Dica: ela funciona com uma coluna inteira de uma vez, não só com um número!
    raise NotImplementedError("Exercício 2 da Aula 2 pendente")


def limpar_pam(df_bruto: pd.DataFrame) -> pd.DataFrame:
    """Executa todas as etapas de limpeza, na ordem."""
    df = renomear_colunas(df_bruto)
    df = converter_valores(df)
    df = pivotar(df)
    df = adicionar_sacas_ha(df)
    return df.sort_values(["local", "ano"]).reset_index(drop=True)


# ---------------------------------------------------------------------------
# 3. Salvar
# ---------------------------------------------------------------------------

def arquivo_processado(nivel: str) -> Path:
    """Caminho do arquivo tratado de um nível ("uf" ou "municipio")."""
    return DIR_PROCESSADOS / f"pam_soja_{nivel}.parquet"


def coletar(nivel: str = "uf", ultimos_anos: int = 20) -> pd.DataFrame:
    """Baixa, guarda o bruto em data/raw, limpa e guarda o tratado em data/processed."""
    url = montar_url_pam(nivel, ultimos_anos)
    print(f"Baixando: {url}")
    bruto = baixar_pam(url)

    DIR_RAW.mkdir(parents=True, exist_ok=True)
    DIR_PROCESSADOS.mkdir(parents=True, exist_ok=True)
    bruto.to_csv(DIR_RAW / f"pam_soja_{nivel}.csv", index=False)

    tratado = limpar_pam(bruto)
    tratado.to_parquet(arquivo_processado(nivel), index=False)
    print(f"OK: {len(tratado)} linhas salvas em {arquivo_processado(nivel)}")
    return tratado
