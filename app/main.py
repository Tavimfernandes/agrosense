"""Ponto de entrada do app.  Rode com:  streamlit run app/main.py"""

import streamlit as st

st.set_page_config(page_title="AgroSense", page_icon=":material/eco:", layout="wide")

paginas = {
    "Visão geral": [
        st.Page("views/inicio.py", title="Início", icon=":material/home:", default=True),
    ],
    "Análise": [
        st.Page("views/exploracao.py", title="Exploração de dados", icon=":material/bar_chart:"),
        st.Page("views/previsao.py", title="Previsão de produtividade", icon=":material/trending_up:"),
        st.Page("views/zonas.py", title="Zonas produtivas", icon=":material/scatter_plot:"),
        st.Page("views/indicadores.py", title="Indicadores da safra", icon=":material/monitoring:"),
    ],
    "Inteligência artificial": [
        st.Page("views/assistente.py", title="Agrônomo virtual", icon=":material/smart_toy:"),
    ],
    "Projeto": [
        st.Page("views/sobre.py", title="Sobre o modelo", icon=":material/info:"),
    ],
}

navegacao = st.navigation(paginas)
navegacao.run()
