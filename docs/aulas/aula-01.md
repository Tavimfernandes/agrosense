# Aula 1 — Estrutura do projeto e app Streamlit base

**Objetivo:** sair com o projeto rodando localmente, entender *por que* ele está organizado assim
e escrever suas primeiras funções guiadas por testes.

---

## 1. Conceitos da aula

### 1.1 Por que separar `app/` e `src/`?
- `app/` é só **tela**: lê inputs, chama funções, mostra resultados.
- `src/agrosense/` é a **lógica**: cálculos, dados, modelos, IA.

Lógica fora da tela pode ser testada com `pytest` sem abrir navegador, e pode ser reaproveitada
depois (numa API FastAPI, num notebook, num job agendado). É o mesmo princípio de separar
componentes de apresentação e hooks/serviços no React.

### 1.2 O "src layout" e o `pip install -e .`
O código fica em `src/agrosense/`. O `pyproject.toml` descreve o pacote, e `pip install -e .`
instala em modo **editável**: o Python passa a enxergar `import agrosense` de qualquer lugar,
e qualquer alteração nos arquivos vale na hora (sem reinstalar).
Paralelo com o front: é co/7+mo o `package.json` + `npm link`.

### 1.3 Ambiente virtual (`.venv`)
Cada projeto tem suas próprias bibliotecas, isoladas do Python do sistema
(equivalente ao `node_modules` por projeto). Sempre ative o `.venv` antes de trabalhar.

### 1.4 Como o Streamlit funciona (o mais importante da aula)
**A cada interação, o script inteiro roda de novo, de cima a baixo.**
Mudou um `number_input`? O Streamlit reexecuta `inicio.py` e redesenha a tela.
Não existe `onChange` nem `useState` explícito: o valor do widget é simplesmente o retorno da função.

```python
producao = st.number_input("Produção")   # retorna o valor atual
```

Consequências que vamos tratar nas próximas aulas:
- operações caras (baixar dados, treinar modelo) precisam de **cache** (`@st.cache_data`);
- estado que deve sobreviver entre execuções vai em `st.session_state`.

### 1.5 Navegação multipágina
`app/main.py` usa `st.navigation` com `st.Page` — cada arquivo em `app/views/` é uma página.
Parecido com um array de rotas no React Router.

### 1.6 TDD (testes antes do código)
Os testes em `tests/test_utils.py` **já estão escritos**. Seu trabalho é fazer eles passarem.
Ciclo: rodar teste (vermelho) → implementar → rodar teste (verde) → refatorar.

---

## 2. Passo a passo (PowerShell no VS Code)

```powershell
cd D:\agrosense

# 1. Criar e ativar o ambiente virtual
python -m venv .venv
.\.venv\Scripts\Activate.ps1
#   Se der erro de "execução de scripts desabilitada":
#   Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

# 2. Instalar dependências e o próprio projeto
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .

# 3. Rodar os testes (4 devem falhar — são os exercícios)
pytest -v

# 4. Subir o app
streamlit run app/main.py
```

No VS Code: `Ctrl+Shift+P` → **Python: Select Interpreter** → escolha `.venv`.

**Checkpoint:** o app abre no navegador, a página Início mostra uma caixa azul dizendo
"Exercício 1 da Aula 1 pendente". Navegue pelas outras páginas no menu lateral.

---

## 3. Leitura guiada (antes de codar)

Leia nesta ordem e tente explicar cada arquivo com suas palavras:
1. `src/agrosense/config.py` — por que `parents[2]`? O que `Path` oferece a mais que string?
Resposta: parents[2] é pra subir duas pastas e Path oferece o caminho do arquivo, ou seja, esse código mostra que a raíz do projeto está duas pastas acima de onde está esse arquivo.

2. `src/agrosense/utils.py` — estude `formatar_numero_br` (o exemplo pronto).
3. `app/views/inicio.py` — repare no `try / except / else`. Por que tratamos `NotImplementedError`
   e `ValueError` separadamente?
Resposta: Por que NotImplementedError é um caso de erro específico que ocorreu só por não ser implementado, e o ValueError entra como um fallback para os outros erros.
4. `tests/test_utils.py` — o que é `pytest.approx` e por que usar com números decimais?
Resposta: não consegui entender se puder me explicar melhor.

---

## 4. Exercícios

### Exercício 1 — `calcular_rendimento`  (em `src/agrosense/utils.py`)
Implemente seguindo os comentários `TODO`.
- 1 tonelada = 1.000 kg.
- Validações: área ≤ 0 → `ValueError`; produção negativa → `ValueError`.

**Pronto quando:** `pytest -v` mostrar os 3 testes de rendimento passando.

### Exercício 2 — `kg_ha_para_sacas_ha`
Converta kg/ha em sacas/ha usando a constante `KG_POR_SACA`.

**Pronto quando:** todos os 6 testes passarem e a calculadora do app mostrar
**3.600 kg/ha** e **60,0 sc/ha** com os valores padrão.

### Exercício 3 — desafio (opcional)
Adicione na calculadora um terceiro campo **"Preço da saca (R$)"** e mostre a
**receita estimada por hectare**. Regras:
- a conta deve ser uma função nova em `utils.py` (não na tela!);
- escreva o teste dela *antes* de implementar.

### Exercício 4 — Git
```powershell
git init
git add .
git commit -m "chore: estrutura inicial do projeto"
```
Crie o repositório no GitHub e faça o push. A partir de agora, um commit por exercício.

---

## 5. Perguntas de fixação
1. O que acontece no Streamlit quando você muda o valor de um `number_input`?
Resposta: ele renderiza novamente a tela pois não há um controlador de estado
2. Por que a regra de cálculo não deve ficar dentro de `inicio.py`?
inicio.py é camada visual, está em app. Camada lógica e regra de cálculo deve ficar em src/
3. Qual a diferença entre `pip install -e .` e `pip install agrosense`?
`pip install -e .` instala o projeto em modo editável e o install agrosense eu não sei
4. Por que `data/raw/` está no `.gitignore`?
não sei

Quando terminar, me mande seu `utils.py` (ou só diga "terminei") e as respostas — eu corrijo
e seguimos para a **Aula 2: coleta de dados do IBGE e página de exploração**.
