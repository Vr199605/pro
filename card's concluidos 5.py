# dashboard.py
# 🌱 Dashboard de Metas - Streamlit Cloud Ready

import sys
import subprocess

# ----------------------------
# Instalação automática de pacotes se não estiverem presentes
# ----------------------------
def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

try:
    import streamlit as st
except ImportError:
    install("streamlit==1.27.0")
    import streamlit as st

try:
    import pandas as pd
except ImportError:
    install("pandas==2.1.1")
    import pandas as pd

try:
    import plotly.express as px
    import plotly.graph_objects as go
except ImportError:
    install("plotly==5.16.1")
    import plotly.express as px
    import plotly.graph_objects as go

# ----------------------------
# CONFIGURAÇÃO DA PÁGINA
# ----------------------------
st.set_page_config(
    page_title="Dashboard de Metas",
    layout="wide",
    page_icon="📊"
)

URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vSlQ9u5x09qR0dAKJsMC-fXTvJWRWPzMrXpaGaojOPblRrJYbx4Q-xalzh2hmf2WtwHRoLVIBOdL_HC/pub?output=csv"

# ----------------------------
# MAPEAMENTO DE NOMES
# ----------------------------
NOME_MAPPING = {
    'Werbet': 'Werbet', 'Werker Alencar': 'Werbet', 'Werbet Alencar': 'Werbet',
    'Pamela': 'Pamela', 'Pamela Crédita': 'Pamela', 'Pamela Cri': 'Pamela', 'Pamela Cristina': 'Pamela',
    'Ana Clara': 'Ana Clara', 'Ana Clara Souza': 'Ana Clara',
    'Danilo': 'Danilo', 'Danilo Neder': 'Danilo',
    'Natalie': 'Natalie', 'Natalie Lopes': 'Natalie',
    'Andressa': 'Andressa',
    'Rafael': 'Rafael', 'Rafael Miguel': 'Rafael',
    'Thaís': 'Thaís', 'Thais Mendonca': 'Thaís', 'Thais': 'Thaís', 'Thaki': 'Thaís'
}

# ----------------------------
# METAS MENSAIS
# ----------------------------
META_MENSAL_POR_COMERCIAL = {
    "Janeiro": { "Andressa": 22, "Rafael": 22, "Thaís": 22, "Ana Clara": 44, "Danilo": 44, "Pamela": 44, "Natalie": 44, "Werbet": 44 },
    "Fevereiro": { "Andressa": 20, "Rafael": 20, "Thaís": 20, "Ana Clara": 40, "Danilo": 40, "Pamela": 40, "Natalie": 40, "Werbet": 40 },
    "Março": { "Andressa": 21, "Rafael": 21, "Thaís": 21, "Ana Clara": 42, "Danilo": 42, "Pamela": 42, "Natalie": 42, "Werbet": 42 },
    "Abril": { "Andressa": 22, "Rafael": 22, "Thaís": 22, "Ana Clara": 44, "Danilo": 44, "Pamela": 44, "Natalie": 44, "Werbet": 44 },
    "Maio": { "Andressa": 22, "Rafael": 22, "Thaís": 22, "Ana Clara": 44, "Danilo": 44, "Pamela": 44, "Natalie": 44, "Werbet": 44 },
    "Junho": { "Andressa": 21, "Rafael": 21, "Thaís": 21, "Ana Clara": 42, "Danilo": 42, "Pamela": 42, "Natalie": 42, "Werbet": 42 },
    "Julho": { "Andressa": 23, "Rafael": 23, "Thaís": 23, "Ana Clara": 46, "Danilo": 46, "Pamela": 46, "Natalie": 46, "Werbet": 46 },
    "Agosto": { "Andressa": 21, "Rafael": 21, "Thaís": 21, "Ana Clara": 42, "Danilo": 42, "Pamela": 42, "Natalie": 42, "Werbet": 42 },
    "Setembro": { "Andressa": 22, "Rafael": 22, "Thaís": 22, "Ana Clara": 44, "Danilo": 44, "Pamela": 44, "Natalie": 44, "Werbet": 44 },
    "Outubro": { "Andressa": 23, "Rafael": 23, "Thaís": 23, "Ana Clara": 46, "Danilo": 46, "Pamela": 46, "Natalie": 46, "Werbet": 46 },
    "Novembro": { "Andressa": 21, "Rafael": 21, "Thaís": 21, "Ana Clara": 42, "Danilo": 42, "Pamela": 42, "Natalie": 42, "Werbet": 42 },
    "Dezembro": { "Andressa": 22, "Rafael": 22, "Thaís": 22, "Ana Clara": 44, "Danilo": 44, "Pamela": 44, "Natalie": 44, "Werbet": 44 }
}

# ----------------------------
# FUNÇÃO DE META TOTAL
# ----------------------------
def meta_mensal_total(nome, meses):
    return sum(META_MENSAL_POR_COMERCIAL[m].get(nome, 0) for m in meses)

# ----------------------------
# CARREGAR DADOS
# ----------------------------
@st.cache_data
def load_data():
    try:
        df = pd.read_csv(URL)
        df['Data de Conclusão'] = pd.to_datetime(df['Data de Conclusão'], dayfirst=True, errors='coerce')
        df.dropna(subset=['Data de Conclusão'], inplace=True)
        df['Ano'] = df['Data de Conclusão'].dt.year
        df['Mês'] = df['Data de Conclusão'].dt.strftime('%B')
        meses_trad = {
            'January': 'Janeiro', 'February': 'Fevereiro', 'March': 'Março', 'April': 'Abril',
            'May': 'Maio', 'June': 'Junho', 'July': 'Julho', 'August': 'Agosto',
            'September': 'Setembro', 'October': 'Outubro', 'November': 'Novembro', 'December': 'Dezembro'
        }
        df['Mês'] = df['Mês'].map(meses_trad).fillna(df['Mês'])

        df['Comercial_Padronizado'] = df['Comercial/Capitão'].astype(str)
        for nome_ori, nome_pad in NOME_MAPPING.items():
            df.loc[df['Comercial/Capitão'].str.contains(nome_ori, case=False, na=False), 'Comercial_Padronizado'] = nome_pad

        nomes_validos = list(NOME_MAPPING.values())
        df = df[df['Comercial_Padronizado'].isin(nomes_validos)]
        return df
    except Exception as e:
        st.error(f"Erro ao carregar dados: {str(e)}")
        return pd.DataFrame()

df = load_data()

# ----------------------------
# ESTILO CSS
# ----------------------------
st.markdown("""
<style>
.big-font { font-size:30px !important; font-weight: bold; color: #0d6efd; }
.stDataFrame div.row_heading, .stDataFrame div.col_heading { font-weight: bold; font-size: 16px; }
.stDataFrame td { padding: 8px; }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# FUNÇÃO DE COR PARA KPI
# ----------------------------
def color_atingimento(val):
    if val >= 100:
        return 'background-color: #28a745; color: white; font-weight: bold'
    else:
        return 'background-color: #dc3545; color: white; font-weight: bold'

# ----------------------------
# APP
# ----------------------------
if df.empty:
    st.error("❌ Não foi possível carregar os dados. Verifique a conexão com a planilha.")
else:
    tab_intro, tab_mensal, tab_anual, tab_explicacao = st.tabs([
        "✨ Apresentação", 
        "📊 Performance Mensal", 
        "📊 Consolidado Anual",
        "📘 Explicação"
    ])

    # ABA INTRO
    with tab_intro:
        st.markdown('<h1 class="big-font">🌱 Bem-vindo ao nosso painel de metas!</h1>', unsafe_allow_html=True)
        st.markdown("""
        Este não é apenas um lugar de números, mas um espaço para celebrarmos juntos o esforço e a superação diária.  
        Cada avanço é como uma semente que se transforma em fruto.  
        Aqui, transformamos resultados em **jogo coletivo**, onde a vitória é do **time todo**.  
        🚀 **Nosso objetivo: superar limites, crescer juntos e construir uma história de conquistas.**
        """)
        st.snow()

    # ABA PERFORMANCE MENSAL
    with tab_mensal:
        st.sidebar.header("Filtros - Mensal")
        anos_disponiveis = sorted(df['Ano'].unique())
        ano_selecionado = st.sidebar.selectbox("Ano", anos_disponiveis, index=len(anos_disponiveis)-1)
        ordem_meses = list(META_MENSAL_POR_COMERCIAL.keys())
        meses_disponiveis = sorted(df['Mês'].unique(), key=lambda x: ordem_meses.index(x) if x in ordem_meses else len(ordem_meses))
        meses_selecionados = st.sidebar.multiselect("Meses", meses_disponiveis, default=meses_disponiveis)
        df_filtrado = df[(df['Ano']==ano_selecionado) & (df['Mês'].isin(meses_selecionados))]

        if not df_filtrado.empty:
            tabela_mensal = df_filtrado.groupby('Comercial_Padronizado').size().reset_index(name='Realizado')
            tabela_mensal['Meta'] = tabela_mensal['Comercial_Padronizado'].apply(lambda x: meta_mensal_total(x, meses_selecionados))
            tabela_mensal['Atingimento (%)'] = (tabela_mensal['Realizado']/tabela_mensal['Meta']*100).round(2)
            
            st.dataframe(
                tabela_mensal.style.format({'Atingimento (%)':'{:.2f}%'}).applymap(color_atingimento, subset=['Atingimento (%)']),
                use_container_width=True
            )

            # Gráfico Barras
            fig_barras = px.bar(
                tabela_mensal, 
                x='Comercial_Padronizado', 
                y=['Realizado','Meta'],
                barmode='group',
                text_auto=True,
                title='Realizado vs Meta por Comercial'
            )
            st.plotly_chart(fig_barras, use_container_width=True)

            # Gráfico Pizza
            total_realizado = tabela_mensal['Realizado'].sum()
            total_meta = tabela_mensal['Meta'].sum()
            fig_pie = px.pie(
                names=['Atingido','Não atingido'],
                values=[total_realizado, max(0,total_meta-total_realizado)],
                color=['Atingido','Não atingido'],
                color_discrete_map={'Atingido':'#28a745','Não atingido':'#dc3545'},
                title="Progresso Mensal"
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        else:
            st.warning("⚠ Nenhum dado encontrado para os filtros selecionados.")

    # ABA CONSOLIDADO ANUAL
    with tab_anual:
        st.sidebar.header("Filtros - Anual")
        meses_2_semestre_default = ["Julho","Agosto","Setembro","Outubro","Novembro","Dezembro"]
        meses_2_semestre = st.sidebar.multiselect("Meses (2º Semestre)", meses_2_semestre_default, default=meses_2_semestre_default)
        df_2_semestre = df[(df['Ano']==ano_selecionado) & (df['Mês'].isin(meses_2_semestre))]

        if not df_2_semestre.empty:
            tabela_anual = df_2_semestre.groupby('Comercial_Padronizado').size().reset_index(name='Realizado')
            tabela_anual['Meta'] = tabela_anual['Comercial_Padronizado'].apply(lambda x: meta_mensal_total(x, meses_2_semestre))
            tabela_anual['Atingimento (%)'] = (tabela_anual['Realizado']/tabela_anual['Meta']*100).round(2)

            st.dataframe(
                tabela_anual.style.format({'Atingimento (%)':'{:.2f}%'}).applymap(color_atingimento, subset=['Atingimento (%)']),
                use_container_width=True
            )

            # Gráfico Barras
            fig_barras_anual = px.bar(
                tabela_anual,
                x='Comercial_Padronizado',
                y=['Realizado','Meta'],
                barmode='group',
                text_auto=True,
                title="Realizado vs Meta - 2º Semestre"
            )
            st.plotly_chart(fig_barras_anual, use_container_width=True)

            # Radar Chart
            fig_radar = go.Figure()
            for i, row in tabela_anual.iterrows():
                fig_radar.add_trace(go.Scatterpolar(
                    r=[row['Atingimento (%)']] * len(meses_2_semestre),
                    theta=meses_2_semestre,
                    fill='toself',
                    name=row['Comercial_Padronizado']
                ))
            fig_radar.update_layout(
                polar=dict(radialaxis=dict(visible=True, range=[0,150])),
                title="Radar de Performance por Comercial"
            )
            st.plotly_chart(fig_radar, use_container_width=True)

            # Heatmap
            tabela_heatmap = df_2_semestre.groupby(['Comercial_Padronizado','Mês']).size().unstack(fill_value=0)
            for c in tabela_heatmap.columns:
                tabela_heatmap[c] = tabela_heatmap[c]/tabela_heatmap[c].max()*100
            fig_heatmap = px.imshow(
                tabela_heatmap,
                text_auto=True,
                color_continuous_scale='RdYlGn',
                title="Heatmap de Atingimento Mensal"
            )
            st.plotly_chart(fig_heatmap, use_container_width=True)
        else:
            st.warning("⚠ Nenhum dado encontrado para os filtros selecionados no segundo semestre.")

    # ABA EXPLICAÇÃO DIDÁTICA
    with tab_explicacao:
        st.header("📘 Como interpretar os resultados")
        st.markdown("""
        **1️⃣ Tabela de Performance:**  
        - Mostra quantos objetivos cada comercial **realizou** versus a **meta estipulada**.  
        - A coluna `Atingimento (%)` indica se a meta foi alcançada:
            - 🔴 Abaixo de 100%  
            - 🟢 Meta atingida ou superada  

        **2️⃣ Gráfico de Barras:**  
        - Compara visualmente o **Realizado x Meta** para cada comercial.  

        **3️⃣ Radar Chart:**  
        - Permite comparar todos os comerciais em **todos os meses selecionados**.  

        **4️⃣ Heatmap de Atingimento Mensal:**  
        - Cada célula representa a **performance de um comercial em um mês específico**.  
        - Verde escuro = desempenho alto; vermelho = desempenho baixo.  

        ✅ Use os **filtros na barra lateral** para explorar meses e semestres e entender tendências.  
        💡 Este dashboard ajuda a **identificar oportunidades de melhoria** e **celebrar conquistas do time**.
        """)
