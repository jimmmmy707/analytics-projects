import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ------------------------------
# Configuração da página
# ------------------------------
st.set_page_config(page_title="Dashboard Simples", layout="wide")
st.title("📊 Dashboard de Dados Fictícios")

# ------------------------------
# Dados fictícios gerados no código
# ------------------------------
np.random.seed(42)
produtos = ["Produto A", "Produto B", "Produto C", "Produto D", "Produto E"]
meses = ["Jan", "Fev", "Mar", "Abr"]

dados = pd.DataFrame({
    "Produto": np.tile(produtos, len(meses)),
    "Mês": np.repeat(meses, len(produtos)),
    "Vendas": np.random.randint(50, 200, len(produtos)*len(meses)),
    "Lucro": np.random.randint(1000, 5000, len(produtos)*len(meses))
})

# ------------------------------
# Menu lateral
# ------------------------------
st.sidebar.header("Menu")
opcao = st.sidebar.selectbox("Escolha uma visualização:", 
                             ["Tabela de Dados", "Gráfico de Vendas", "Gráfico de Lucro"])

# Filtragem opcional por produtos
produtos_selecionados = st.sidebar.multiselect(
    "Selecione produto(s):",
    options=produtos,
    default=produtos
)

dados_filtrados = dados[dados["Produto"].isin(produtos_selecionados)]

# ------------------------------
# Conteúdo principal baseado no menu
# ------------------------------
if opcao == "Tabela de Dados":
    st.subheader("📋 Tabela de Dados")
    st.dataframe(dados_filtrados)

elif opcao == "Gráfico de Vendas":
    st.subheader("📈 Vendas por Mês")
    fig_vendas = px.bar(
        dados_filtrados,
        x="Mês",
        y="Vendas",
        color="Produto",
        barmode="group",
        title="Vendas por Produto e Mês"
    )
    st.plotly_chart(fig_vendas, use_container_width=True)

elif opcao == "Gráfico de Lucro":
    st.subheader("💰 Lucro por Produto")
    fig_lucro = px.pie(
        dados_filtrados,
        names="Produto",
        values="Lucro",
        title="Distribuição do Lucro por Produto"
    )
    st.plotly_chart(fig_lucro, use_container_width=True)
