"""Configurações centrais do projeto.

Tudo que é "constante do domínio" ou caminho de pasta mora aqui.
Assim, se algo mudar, você altera em um lugar só.
"""

from pathlib import Path

# config.py está em src/agrosense/ -> subimos 2 níveis para chegar na raiz
RAIZ_PROJETO = Path(__file__).resolve().parents[2]
DIR_DADOS = RAIZ_PROJETO / "data"
DIR_RAW = DIR_DADOS / "raw"
DIR_PROCESSADOS = DIR_DADOS / "processed"

CULTURA = "Soja"

UFS_CENTRO_OESTE = {
    "MT": "Mato Grosso",
    "MS": "Mato Grosso do Sul",
    "GO": "Goiás",
    "DF": "Distrito Federal",
}

# Uma saca de soja tem 60 kg (padrão do mercado brasileiro)
KG_POR_SACA = 60

# 1 alqueire goiano = 4,84 hectares (medida muito usada em GO e no DF)
HA_POR_ALQUEIRE_GOIANO = 4.84
