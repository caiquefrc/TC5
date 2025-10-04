import streamlit as st
import pandas as pd
from functions.trata_texto import trata_texto
#from functions.carrega_vagas import carrega_vagas

lst_hab_con = []
#df_vagas = carrega_vagas()
df_vagas = pd.read_csv(r'files/vagas.csv', sep = ';')
colunas_mostrar = ['titulo_vaga', 'estado', 'cidade', 'nivel_academico',
                       'nivel profissional', 'nivel_ingles', 'areas_atuacao',
                       'principais_atividades', 'competencia_tecnicas_e_comportamentais']

st.session_state.lst_hab_con = []

def add_filtro(x):
    st.session_state.lst_hab_con.append(x)

def zera_filtro():
    st.session_state.lst_hab_con = []

st.write('## Pesquisa de Vagas Anuciadas')

st.divider()

st.subheader('Insira palavras chaves para encontrar vagas')

st.write('Insira habilidades, conhecimentos e palavras associadas a função que você procura.')
st.write('Use o campo abaixo para escrever sua habilidade/conhecimento e adicione-o como filtro clicanco no botao "Adicionar"')
st.write('Dica: escreva apenas a palavra chave para obter um resultado melhor. Evite usar artigos e pronomes.')

st.divider()

novo_filtro = st.text_input('Digite uma habilidade/conhecimento')

if st.button('Adicionar'):
    if novo_filtro and novo_filtro not in [filtro for filtro in st.session_state.lst_hab_con]:
        add_filtro(novo_filtro)

if st.session_state.lst_hab_con:
    st.subheader('Habilidades/Conhecimentos adicionados:')
    st.write(', '.join(st.session_state.lst_hab_con))
    st.write(len(st.session_state.lst_hab_con))

#if st.button("Adicionar"):
    #    if isinstance(novo_filtro, str):
    #    st.session_state.lst_hab_con.append(novo_filtro)
    #    lista_filtros = st.session_state.lst_hab_con
    #    st.session_state.lst_hab_con = list(set(lst_hab_con))
#    filtros_add = ', '.join(item for item in lista_filtros)


#if len(lst_hab_con) > 0:
    #    st.subheader('Habilidades/Conhecimentos adicionados:')
    #st.write(filtros_add)
    #st.write()

if st.button('Limpar filtros'):
    zera_filtro()

if st.button('Pesquisar vagas'):

    if len(st.session_state.lst_hab_con) == 0:
        st.warning('Sem filtros preenchidos')

    else:
        lst_filtro = []
        for entrada in lst_hab_con:
            texto = trata_texto(texto)
            lst_filtro.append(texto.split())

        df_filtrado = df_vagas.copy()
        for filtro in lst_filtro:
            df_filtrado = df_filtrado[filtro in df_filtrado.feature]
            st.write(f'- Palavra chave: {filtro} - resultados encontrados: {df_filtrado.shape[0]}')
            if df_filtrado.shape[0] == 0:
                st.write('Não há resultados que contemplem uma combinação de todas as palavras chaves :(')
                break

        if df_filtrado.shape[0] > 0:
            st.write('Foram encontradas as seguintes vagas')
            st.dataframe(df_filtrado[colunas_mostrar].iloc[:20,:])
            if df_filtrado.shape[0] > 20:
                st.write('Mostrando os 20 primeiros resultados')


