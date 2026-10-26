"""Funções utilitárias de domínio agrícola.

Regra de ouro do projeto: lógica fica em `src/`, a tela (Streamlit) só chama.
Isso permite testar tudo com pytest sem abrir o navegador.
"""

from agrosense.config import HA_POR_ALQUEIRE_GOIANO, KG_POR_SACA


def formatar_numero_br(valor: float, casas: int = 0) -> str:
    """Formata um número no padrão brasileiro (1.234,5).

    Exemplo pronto para você estudar antes dos exercícios.

    >>> formatar_numero_br(1234567.891, 2)
    '1.234.567,89'
    """
    texto = f"{valor:,.{casas}f}"  # padrão americano: 1,234,567.89
    # Troca os separadores usando um caractere temporário
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


# =====================================================================
# EXEMPLOS RESOLVIDOS (reforço da Aula 1)
# Estas duas funções têm o MESMO formato dos exercícios 1 e 2.
# Estude linha a linha e depois faça os exercícios seguindo o modelo.
# =====================================================================


def calcular_densidade_plantas(numero_plantas: float, area_ha: float) -> float:
    """Calcula quantas plantas existem por metro quadrado.

    Exemplo: 300.000 plantas em 1 ha  ->  30 plantas/m².
    """
    # Passo 1: validar a área. Se for inválida, PARAMOS aqui com um erro.
    # "raise" interrompe a função na hora (parecido com "throw new Error" no JS).
    if area_ha <= 0:
        raise ValueError("A área deve ser maior que zero.")

    # Passo 2: validar o número de plantas.
    if numero_plantas < 0:
        raise ValueError("O número de plantas não pode ser negativo.")

    # Passo 3: converter a unidade (1 hectare = 10.000 m²)...
    area_m2 = area_ha * 10_000   # o "_" é só para facilitar a leitura do número

    # ...e devolver o resultado com "return".
    return numero_plantas / area_m2


def ha_para_alqueires_goianos(area_ha: float) -> float:
    """Converte hectares para alqueires goianos.

    Usamos a constante do config em vez de escrever 4.84 aqui ("número mágico").
    """
    return area_ha / HA_POR_ALQUEIRE_GOIANO


def calcular_rendimento(producao_t: float, area_ha: float) -> float:
    """Calcula o rendimento médio em kg/ha.

    Args:
        producao_t: produção total em toneladas.
        area_ha: área colhida em hectares.

    Returns:
        Rendimento em quilos por hectare.

    Raises:
        ValueError: se a área for menor ou igual a zero,
            ou se a produção for negativa.
    """

    if area_ha <= 0:
        raise ValueError("A área deve ser maior que zero")

    if producao_t < 0:
        raise ValueError("A produção não pode ser negativa")

    return (producao_t * 1_000) / area_ha


def kg_ha_para_sacas_ha(rendimento_kg_ha: float) -> float:
    """Converte rendimento de kg/ha para sacas/ha.

    Dica: use a constante KG_POR_SACA (já importada) em vez de escrever 60.
    """
    return rendimento_kg_ha / KG_POR_SACA

def receita_por_hectare(sacas_ha: float, preco_saca: float) -> float:
    """Calcula a receita bruta por hectare em reais."""
    if preco_saca < 0:
        raise ValueError("O preço da saca não pode ser negativo")

    if sacas_ha < 0:
        raise ValueError("O rendimento em sacas não pode ser negativo.")
    
    return sacas_ha * preco_saca