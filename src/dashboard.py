import streamlit as st
import matplotlib.pyplot as plt

from processamento_dados import carregar_dados

# ==========================================
# Configuração da página
# ==========================================

st.set_page_config(
    page_title="Dashboard Global Superstore",
    layout="wide"
)

# ==========================================
# Título
# ==========================================

st.title("Dashboard Global Superstore")

st.markdown("""
Dashboard desenvolvido com base no dataset Global Superstore.
Apresenta uma análise das vendas, lucros, regiões e impacto dos descontos.
""")

# ==========================================
# Carregar dados
# ==========================================

df = carregar_dados()

# ==========================================
# Métricas principais
# ==========================================

st.subheader("Visão Geral dos Dados")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Registos", len(df))

with col2:
    st.metric("Vendas Totais", f"{df['Sales'].sum():,.0f}")

with col3:
    st.metric("Lucro Total", f"{df['Profit'].sum():,.0f}")

# ==========================================
# Tabela
# ==========================================

st.subheader("Amostra dos Dados")
st.dataframe(df.head())

# ==========================================
# Top 5 regiões
# ==========================================

top5_regions = df['Region'].value_counts().head(5).index

# ==========================================
# Gráfico 1
# Evolução das Vendas
# ==========================================

st.subheader("Gráfico 1 - Evolução das Vendas nas 5 Principais Regiões")

sales_year_region = (
    df[df['Region'].isin(top5_regions)]
    .groupby(['Year', 'Region'])['Sales']
    .sum()
    .reset_index()
)

fig1, ax1 = plt.subplots(figsize=(10, 6))

for region in top5_regions:

    dados = sales_year_region[
        sales_year_region['Region'] == region
    ]

    ax1.plot(
        dados['Year'],
        dados['Sales'],
        marker='o',
        label=region
    )

ax1.set_title("Evolução das Vendas nas 5 Principais Regiões")
ax1.set_xlabel("Ano")
ax1.set_ylabel("Vendas Totais")
ax1.legend(title="Região")
ax1.grid(True)

st.pyplot(fig1)

# ==========================================
# Gráfico 2
# Lucro por Categoria
# ==========================================

st.subheader("Gráfico 2 - Lucro por Categoria nas 5 Principais Regiões")

profit_category_region = (
    df[df['Region'].isin(top5_regions)]
    .groupby(['Category', 'Region'])['Profit']
    .sum()
    .unstack()
)

fig2, ax2 = plt.subplots(figsize=(10, 6))

profit_category_region.plot(
    kind='bar',
    ax=ax2
)

ax2.set_title("Lucro por Categoria nas 5 Principais Regiões")
ax2.set_xlabel("Categoria")
ax2.set_ylabel("Lucro Total")
ax2.legend(title="Região")

st.pyplot(fig2)

# ==========================================
# Gráfico 3
# Contribuição das Regiões
# ==========================================

st.subheader("Gráfico 3 - Contribuição das 5 Principais Regiões para as Vendas")

sales_region = (
    df.groupby('Region')['Sales']
    .sum()
    .sort_values(ascending=False)
)

top5_sales = sales_region.head(5)

fig3, ax3 = plt.subplots(figsize=(8, 8))

ax3.pie(
    top5_sales,
    labels=top5_sales.index,
    autopct='%1.1f%%',
    startangle=90
)

ax3.set_title(
    "Contribuição das 5 Principais Regiões para as Vendas"
)

st.pyplot(fig3)

# ==========================================
# Gráfico 4
# Relação Desconto vs Lucro
# ==========================================

st.subheader("Gráfico 4 - Relação entre Desconto e Lucro")

fig4, ax4 = plt.subplots(figsize=(10, 6))

scatter = ax4.scatter(
    df['Discount'],
    df['Profit'],
    s=df['Sales'] / 30,
    alpha=0.5
)

ax4.set_title("Relação entre Desconto e Lucro")
ax4.set_xlabel("Desconto")
ax4.set_ylabel("Lucro")

st.pyplot(fig4)