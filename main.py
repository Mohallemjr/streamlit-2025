import streamlit as st
import pandas as pd

st.set_page_config(page_title="Finanças", page_icon="💰")

st.markdown("""
# Boas vindas!
## Nosso APP Financeiro!
            
Espero que você curta nossa experiência da nossa solução para organização financeira.

""")
#Widget de upload de dados
file_upload = st.file_uploader(label="Faça upload dos dados aqui", type=['csv'])
#Verifica se algum arquivo foi feito upload
if file_upload:
    #Leitura dos dados
    df = pd.read_csv(file_upload)
    df["Data"]=pd.to_datetime(df["Data"],format="%d/%m/%Y").dt.date

    #Exibição dos dados no App
    exp1 = st.expander("Dados Brutos")
    columns_fmt = {"Valor":st.column_config.NumberColumn("Valor",format="R$%d")}
    exp1.dataframe(df,hide_index=True,column_config=columns_fmt)

    # Visão Instituição
    exp2 = st.expander("Instituições")
    df_instituicao = df.pivot_table(index="Data",columns="Instituição",values="Valor")
    #Adicionar abas na expansão
    tab_data,tab_history,tab_share = exp2.tabs(["Dados","Histórico", "Distribuição"])

    with tab_data:
        st.dataframe(df_instituicao)

    #Adicionando gráfico de linhas
    with tab_history:
        st.line_chart(df_instituicao)
    #obtem a ultima data de dados e cria um gráfico de barra
    with tab_share:

        date = st.selectbox("Filtro Data",options=df_instituicao.index)
        st.bar_chart(df_instituicao.loc[date])

