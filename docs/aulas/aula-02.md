# Aula 2 — Dados reais do IBGE e página de exploração

**Objetivo:** buscar dados oficiais de soja do Centro-Oeste numa API, limpar com **pandas**,
salvar em arquivo e mostrar num painel com filtros e gráficos.

**Competências da vaga que você pratica aqui:** manipulação e processamento de dados com Python
e pandas, dados estruturados, consumo de API.

Formato igual ao reforço da Aula 1: para cada exercício há um **exemplo resolvido parecido**.

---

## 0. Preparar o ambiente

```powershell
cd D:\agrosense
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt      # instala requests e pyarrow (novos)
pytest -v                            # 7 testes novos vão falhar: são os exercícios
```

Arquivos novos desta aula:

| Arquivo | O que é |
|---|---|
| `src/agrosense/dados/ibge.py` | baixa e limpa os dados (tem os exercícios 1 e 2) |
| `scripts/baixar_dados_ibge.py` | script que você roda para baixar tudo |
| `tests/test_ibge.py` | testes da limpeza |
| `app/views/exploracao.py` | a página do painel (tem o exercício 3) |

---

## 1. Conceitos

### 1.1 De onde vêm os dados
O IBGE publica todo ano a **Produção Agrícola Municipal (PAM)**: área plantada, área colhida,
produção e rendimento de cada cultura em cada município. Os dados ficam no **SIDRA**, que tem uma
API REST pública e gratuita, igual às APIs que você consome no front.

Abra esta URL no navegador e veja o JSON que volta:
```
https://apisidra.ibge.gov.br/values/t/1612/n3/51/v/112/p/last%203/c81/2713
```
Lendo a URL por partes: tabela `1612` · nível `n3` (UF) código `51` (Mato Grosso) ·
variável `112` (rendimento) · período `last 3` (últimos 3 anos) · produto `2713` (soja).

### 1.2 pandas em 5 minutos
Um **DataFrame** é uma tabela (pense numa planilha, ou num array de objetos no JS).
Cada coluna é uma **Series**.

```python
import pandas as pd

df = pd.DataFrame({
    "estado": ["MT", "GO", "MS"],
    "producao_t": [45_000_000, 17_000_000, 13_000_000],
})

df["producao_t"]                        # uma coluna (Series)
df[["estado", "producao_t"]]            # várias colunas (DataFrame) — repare nos colchetes duplos
df[df["producao_t"] > 15_000_000]       # filtrar linhas (como .filter() no JS)
df["producao_mi"] = df["producao_t"] / 1_000_000   # nova coluna calculada
```

A última linha mostra a ideia mais importante do pandas, a **vetorização**: a conta é aplicada na
coluna inteira de uma vez, **sem `for`**. É mais curto e muito mais rápido.

### 1.3 Por que o `.copy()` no começo das funções?
DataFrames são passados por **referência**, como objetos no JS. Sem `.copy()`, a função alteraria
o DataFrame de quem chamou, um efeito colateral escondido. É a mesma ideia de não mutar `props` no React.

### 1.4 Formato longo x largo
A API devolve **uma linha por variável** (formato longo). Para análise queremos **uma coluna por
variável** (formato largo). Quem faz essa virada é a função `pivotar`, já pronta. Leia a docstring
dela: tem um desenho do antes e depois.

### 1.5 Bruto x tratado
- `data/raw/` guarda o dado **exatamente como veio** (CSV). Se a limpeza tiver bug, refazemos sem baixar de novo.
- `data/processed/` guarda o dado **limpo** em **Parquet**: formato colunar, compacto e rápido,
  padrão em big data (Spark e Databricks usam muito; você vai ver na Aula 3).

### 1.6 Cache no Streamlit
Lembra da pergunta 1 da Aula 1? O script roda inteiro a cada clique. Na página de exploração,
a leitura do arquivo está numa função com `@st.cache_data`: o arquivo é lido **uma vez** e o
resultado fica guardado.

---

## 2. Leitura guiada

Abra `src/agrosense/dados/ibge.py` e leia nesta ordem:
1. O comentário do topo (o fluxo do módulo).
2. `montar_url_pam` — compare a URL gerada com a do item 1.1.
3. `baixar_pam` — por que descartamos `registros[0]`? (Dica: veja a resposta da API no navegador.)
4. `renomear_colunas` — **o exemplo pronto**. Entenda cada linha antes dos exercícios.
5. `pivotar` — leia o desenho da docstring.

---

## 3. Exercício 1 — `converter_valores`

### O problema
Tudo que vem da API é **texto**: `"12000000"`, não `12000000`. E às vezes vêm símbolos:

| Símbolo | Significado | Deve virar |
|---|---|---|
| `"-"` | zero absoluto (ninguém plantou) | `0` |
| `"..."` | dado não disponível | vazio (`NaN`) |
| `"X"` | omitido por sigilo | vazio (`NaN`) |

`NaN` ("not a number") é o "vazio" do pandas, parecido com `null`.

### Exemplo resolvido (mesmo formato, outros dados)
Imagine uma tabela de chuva com os mesmos problemas:

```python
chuva = pd.DataFrame({
    "mes": ["1", "2", "3", "4"],
    "chuva_mm": ["120", "-", "...", "85"],
})

# 1. "-" vira "0"  (ainda é texto, por isso "0" entre aspas)
chuva["chuva_mm"] = chuva["chuva_mm"].replace("-", "0")

# 2. texto -> número. errors="coerce" = "o que não der para converter, vira NaN"
chuva["chuva_mm"] = pd.to_numeric(chuva["chuva_mm"], errors="coerce")

# 3. mês: texto -> inteiro
chuva["mes"] = chuva["mes"].astype(int)
```

Resultado: `chuva_mm` = `[120, 0, NaN, 85]` e `mes` = `[1, 2, 3, 4]`.

Teste no terminal para ver acontecendo: rode `python`, cole o código e depois digite `chuva`.

### Sua vez
Em `converter_valores`, faça a mesma coisa trocando `chuva_mm` por `valor` e `mes` por `ano`.
Não esqueça:
- apagar a linha `raise NotImplementedError(...)`;
- **devolver** o DataFrame no final (`return df`). Lembra do `None` da Aula 1? 😉

**Pronto quando:** `pytest -v -k converter` mostrar 4 verdes.

---

## 4. Exercício 2 — `adicionar_sacas_ha`

### Exemplo resolvido
Lembra de `ha_para_alqueires_goianos` da Aula 1? Ela foi escrita para **um número**, mas por causa
da vetorização funciona com **uma coluna inteira**:

```python
fazendas = pd.DataFrame({"area_ha": [48.4, 96.8]})
fazendas["area_alqueires"] = ha_para_alqueires_goianos(fazendas["area_ha"])
# area_alqueires = [10.0, 20.0]
```

### Sua vez
Crie a coluna `rendimento_sc_ha` usando a **sua** `kg_ha_para_sacas_ha` da Aula 1 sobre a
coluna `rendimento_kg_ha`. São 2 linhas: criar a coluna e `return df`.

**Pronto quando:** `pytest -v` mostrar **todos** os testes verdes (inclusive `test_limpar_pam_completo`,
que roda o fluxo inteiro).

---

## 5. Baixar os dados de verdade

Só depois dos exercícios 1 e 2 (a limpeza usa as suas funções):

```powershell
python scripts/baixar_dados_ibge.py
```

Devem aparecer 2 mensagens "OK" e os arquivos em `data/raw/` e `data/processed/`.
O nível município demora um pouco mais: são centenas de municípios.

Depois, **reinicie o Streamlit** (Ctrl+C e `streamlit run app/main.py`) e abra
**Exploração de dados**. Brinque com os filtros: a produtividade média se recalcula usando suas
funções da Aula 1.

---

## 6. Exercício 3 — Gráfico de barras

No final de `app/views/exploracao.py` há um `TODO`. Queremos um gráfico de barras com a
**produção de cada estado** no último ano do filtro.

### Exemplo resolvido (área em vez de produção)
```python
area_por_estado = ultimo_ano.set_index("local")["area_colhida_ha"]
st.bar_chart(area_por_estado, x_label="Estado", y_label="hectares")
```
- `ultimo_ano` já existe na página (é o DataFrame filtrado só no último ano).
- `.set_index("local")` diz ao gráfico que o nome do estado é o **eixo X**.
- `["area_colhida_ha"]` escolhe a coluna que vira a **altura das barras**.

### Sua vez
Faça o mesmo para `producao_t` (troque também o rótulo do eixo Y para toneladas) e apague o `st.info` do exercício.
Como é arquivo de `app/`, basta salvar: o Streamlit atualiza sozinho.

---

## 7. Desafio — Top 10 municípios

Abaixo do gráfico de barras, mostre os **10 municípios que mais produziram soja** no último ano do filtro.

Roteiro:
1. Carregue o nível município: `municipios = carregar("municipio")`. A função com cache já existe; só muda o argumento.
2. Filtre o ano: `municipios[municipios["ano"] == fim]`.
3. Pegue os 10 maiores com `.nlargest(10, "producao_t")`.
4. Mostre com `st.dataframe(..., hide_index=True)`, só com as colunas `local`, `producao_t` e `rendimento_sc_ha`.

Pergunta para pensar: o filtro de estados da barra lateral deveria valer para os municípios também?
O nome vem como "Sorriso - MT". Como você filtraria? (Dica: `.str.endswith(...)`.)

---

## 8. Git

Um commit por exercício, por exemplo:
```powershell
git add .
git commit -m "feat: limpeza dos dados do IBGE"
```
Repare que `data/raw` e `data/processed` **não** entram no commit: é o `.gitignore` da pergunta 4 da Aula 1 funcionando.

---

## 9. Perguntas de fixação
1. O que significa `errors="coerce"` no `pd.to_numeric`? O que aconteceria sem ele?
2. Por que `"-"` vira 0, mas `"..."` vira vazio? Que erro de análise haveria se `"..."` virasse 0?
3. O que é vetorização e por que ela dispensa o `for`?
4. Por que os testes usam uma amostra falsa em vez de chamar a API de verdade?
5. O que o `@st.cache_data` evita na página de exploração?
