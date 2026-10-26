"""Testes das funções utilitárias.

Rode com:  pytest -v
Os testes dos exercícios vão falhar até você implementá-los — é de propósito (TDD).
"""

import pytest

from agrosense.utils import (
    calcular_densidade_plantas,
    calcular_rendimento,
    formatar_numero_br,
    ha_para_alqueires_goianos,
    kg_ha_para_sacas_ha,
    receita_por_hectare,
)


# ---------- Exemplo (já passa) ----------

def test_formatar_numero_br_com_casas():
    assert formatar_numero_br(1234567.891, 2) == "1.234.567,89"


def test_formatar_numero_br_sem_casas():
    assert formatar_numero_br(3600) == "3.600"


# ---------- Exemplos resolvidos (já passam) ----------

def test_densidade_basica():
    # 300.000 plantas em 1 ha (10.000 m²) = 30 plantas/m²
    assert calcular_densidade_plantas(300_000, 1) == pytest.approx(30)


def test_densidade_area_zero_lanca_erro():
    # "with pytest.raises(...)" = "espero que o código aqui dentro DÊ esse erro"
    with pytest.raises(ValueError):
        calcular_densidade_plantas(1000, 0)


def test_densidade_plantas_negativas_lanca_erro():
    with pytest.raises(ValueError):
        calcular_densidade_plantas(-5, 1)


def test_hectares_para_alqueires():
    # 48,4 ha / 4,84 = 10 alqueires
    assert ha_para_alqueires_goianos(48.4) == pytest.approx(10)


# ---------- Exercício 1 ----------

def test_rendimento_basico():
    # 3.600 t em 1.000 ha = 3.600 kg/ha
    assert calcular_rendimento(3600, 1000) == pytest.approx(3600)


def test_rendimento_area_zero_lanca_erro():
    with pytest.raises(ValueError):
        calcular_rendimento(100, 0)


def test_rendimento_producao_negativa_lanca_erro():
    with pytest.raises(ValueError):
        calcular_rendimento(-10, 100)


# ---------- Exercício 2 ----------

def test_sacas_por_hectare():
    # 3.600 kg/ha / 60 kg = 60 sacas/ha
    assert kg_ha_para_sacas_ha(3600) == pytest.approx(60)

# ---------- Exercício 3 ----------

def test_receita_por_hectare():
    # 60 sacas/ha vendidas a R$ 120 = R$ 7.200 por hectare
    assert receita_por_hectare(60, 120) == pytest.approx(7200) 

def test_receita_preco_negativo_lanca_erro():
    with pytest.raises(ValueError):
        receita_por_hectare(60, -10)

def test_receita_sacas_negativas_lanca_erro():
    with pytest.raises(ValueError):
        receita_por_hectare(-5, 120)