# Aula 1 — Reforço: do zero até os exercícios

Primeiro de tudo: não saber por onde começar é **normal**. A parte difícil não é o Python,
é traduzir uma instrução em português para código. Este reforço ensina exatamente essa tradução.

---

## Parte A — Correção da leitura guiada

**1. `parents[2]` e `Path`** — quase lá.
`Path(__file__)` é o caminho *deste arquivo*. `.parents` é a lista das pastas acima dele:

```
D:\agrosense\src\agrosense\config.py
parents[0] -> D:\agrosense\src\agrosense
parents[1] -> D:\agrosense\src
parents[2] -> D:\agrosense          <- raiz do projeto
```

O que `Path` oferece a mais que uma string: juntar caminhos com `/`
(`RAIZ_PROJETO / "data"`), funcionar igual no Windows (`\`) e no Linux (`/`), e métodos
prontos como `.exists()`, `.mkdir()`, `.read_text()`. Com string você faria tudo isso na mão.

**2. `NotImplementedError` x `ValueError`** — metade certa.
O `NotImplementedError` está correto: é "o programador ainda não fez".
Mas o `ValueError` **não** é um fallback genérico. É o erro que *nós mesmos* lançamos quando o
**usuário digita um valor inválido** (área zero, produção negativa). Por isso:

| Erro | De quem é a culpa | O que a tela mostra |
|---|---|---|
| `NotImplementedError` | do desenvolvedor | caixa azul "implemente o exercício" |
| `ValueError` | do usuário (input) | caixa vermelha com a mensagem |

Fallback genérico seria `except Exception:` — e evitamos isso, porque esconde bugs.

**3. `pytest.approx`** — o computador não guarda decimais com precisão perfeita. Teste no terminal:

```powershell
python -c "print(0.1 + 0.2)"
# 0.30000000000000004
```

Então `0.1 + 0.2 == 0.3` dá **False**! O `pytest.approx(0.3)` significa
"aceito qualquer valor *muito próximo* de 0.3". Sempre que o resultado for uma conta com
divisão/decimais, compare com `approx`.

---

## Parte B — Python mínimo para os exercícios

São só 4 peças. Ao lado, o equivalente em JavaScript que você já conhece:

| Python | JavaScript | Para que serve |
|---|---|---|
| `if area_ha <= 0:` | `if (areaHa <= 0) {` | condição (o bloco é o que está **indentado** embaixo) |
| `raise ValueError("msg")` | `throw new Error("msg")` | interrompe a função com erro |
| `return valor` | `return valor` | devolve o resultado |
| `x = a * 1000` | `const x = a * 1000` | variável (sem `const`/`let`) |

Atenção: Python não usa `{ }`. O que define o bloco é a **indentação de 4 espaços**.

---

## Parte C — Exemplo resolvido (abra `src/agrosense/utils.py`)

Adicionei duas funções **já prontas** com o mesmo formato dos exercícios:

| Exemplo pronto | Seu exercício "irmão" |
|---|---|
| `calcular_densidade_plantas` | Exercício 1 — `calcular_rendimento` |
| `ha_para_alqueires_goianos` | Exercício 2 — `kg_ha_para_sacas_ha` |

Rode `pytest -v` e veja: os testes dos exemplos já estão **verdes**.

### Como o exemplo foi construído — a tradução linha a linha

O enunciado era:
1. Se a área for ≤ 0, lance erro.
2. Se o número de plantas for negativo, lance erro.
3. Converta hectare para m² e divida.

| Instrução em português | Código |
|---|---|
| "Se a área for menor ou igual a zero..." | `if area_ha <= 0:` |
| "...lance um ValueError com a mensagem X" | `    raise ValueError("A área deve ser maior que zero.")` |
| "Se plantas for negativo..." | `if numero_plantas < 0:` |
| "...lance erro" | `    raise ValueError("O número de plantas não pode ser negativo.")` |
| "Converta ha para m²" | `area_m2 = area_ha * 10_000` |
| "Divida e devolva" | `return numero_plantas / area_m2` |

**Agora olhe os `TODO` do Exercício 1.** Eles estão escritos exatamente nesse formato de
3 passos. Faça a mesma tradução, linha por linha, trocando:
- `numero_plantas` → `producao_t`
- a mensagem de erro → a que está no `TODO`
- "ha para m² (× 10.000)" → "toneladas para kg (× 1.000)"

E **apague** a linha `raise NotImplementedError(...)` — ela é só o aviso de "falta fazer".

---

## Parte D — Roteiro de cada exercício

### Exercício 1 — `calcular_rendimento`
1. Copie a *estrutura* de `calcular_densidade_plantas` (não o conteúdo).
2. Troque nomes, mensagens e a conversão conforme a Parte C.
3. Rode `pytest -v -k rendimento` (o `-k` roda só os testes com "rendimento" no nome).
4. Verde nos 3? Próximo.

### Exercício 2 — `kg_ha_para_sacas_ha`
Olhe `ha_para_alqueires_goianos`: é **uma linha** dividindo pela constante.
O seu é igual, só muda a constante (`KG_POR_SACA`, que já está importada).
Teste com `pytest -v -k sacas`. Depois rode `streamlit run app/main.py` e veja a calculadora funcionar.

### Exercício 3 — Receita por hectare (desafio)
Siga esta ordem (TDD):

**a) O teste primeiro** — em `tests/test_utils.py`, crie:
```python
def test_receita_por_hectare():
    # 60 sacas/ha vendidas a R$ 120 = R$ 7.200 por hectare
    assert receita_por_hectare(60, 120) == pytest.approx(7200)
```
Não esqueça de adicionar `receita_por_hectare` no `import` lá em cima.
Rode `pytest` → vai dar **vermelho** (a função não existe). Isso é o esperado.

**b) A função** — em `utils.py`, crie `receita_por_hectare(sacas_ha, preco_saca)`.
Pergunta para você responder no código: faz sentido aceitar preço negativo? (Dica: veja o Exercício 1.)
Se decidir validar, escreva também um teste com `pytest.raises`.

**c) A tela** — em `app/views/inicio.py`:
- troque `c1, c2 = st.columns(2)` por `c1, c2, c3 = st.columns(3)`;
- crie `preco = c3.number_input("Preço da saca (R$)", ...)` imitando os outros dois;
- dentro do bloco `else:`, calcule a receita **chamando sua função** e mostre com `st.metric`.
  Para formatar: `f"R$ {formatar_numero_br(receita, 2)}"`.

### Exercício 4 — Git e GitHub
```powershell
git init
git add .
git status          # confira: .venv e data/raw NÃO devem aparecer (graças ao .gitignore)
git commit -m "feat: exercícios da aula 1"
```
No GitHub: **New repository** → nome `agrosense` → *não* marque "Add README" → Create.
Depois copie os comandos que o GitHub mostra em "…or push an existing repository", algo como:
```powershell
git remote add origin https://github.com/SEU-USUARIO/agrosense.git
git branch -M main
git push -u origin main
```

---

## Parte E — Quando travar

1. Leia a **última linha** do erro do `pytest` — ela diz o que aconteceu.
2. Erros comuns de iniciante:
   - `IndentationError` → indentação errada (use 4 espaços).
   - `NameError: name 'x' is not defined` → nome de variável digitado diferente.
   - Teste ainda dá `NotImplementedError` → você esqueceu de apagar o `raise NotImplementedError`.
3. Travou mesmo assim? Me manda o erro (pode colar o texto) e eu te ajudo a ler.
