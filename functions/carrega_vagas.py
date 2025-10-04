import pandas as pd
from functions.trata_texto import  trata_texto, une_dados


def cria_df(lista_indices, lista_json):
    dicio_conteudos = dict(zip(lista_indices, lista_jsons))
    df = pd.DataFrame(dicio_conteudos)
    return df.T


def carrega_vagas():

    df = pd.read_json(r'files/vagas.json')

    # Informações Básicas
    lista_novos_indices = df.columns.to_list()
    lista_jsons = [conteudo for conteudo in df.iloc[0, :]]
    df_vagas_info_basicas = cria_df(lista_novos_indices, lista_jsons)
    df_vagas_info_basicas = df_vagas_info_basicas[['titulo_vaga']]

    # Perfil da Vaga
    lista_novos_indices = df.columns.to_list()
    lista_jsons = [conteudo for conteudo in df.iloc[1, :]]
    df_vagas_perfil = cria_df(lista_novos_indices, lista_jsons)
    df_vagas_perfil = df_vagas_perfil[['estado', 'cidade', 'nivel_academico',
                                       'nivel profissional', 'nivel_ingles',
                                       'areas_atuacao', 'principais_atividades',
                                       'competencia_tecnicas_e_comportamentais']]

    # Criando DF unificado
    df_vagas = df_vagas_info_basicas.merge(df_vagas_perfil, left_index=True, right_index=True)
    for coluna in df_vagas.columns.to_list():
        df_vagas[coluna] = df_vagas[coluna].astype(str)
        df_vagas[coluna] = df_vagas[coluna].fillna('')

    # Tratando dados do DF
    colunas_tratar = ['titulo_vaga', 'nivel_ingles', 'areas_atuacao', 'principais_atividades',
                    'competencia_tecnicas_e_comportamentais']
    #for coluna in colunas_tratar[:2]:
    #    df_vagas[coluna] = df_vagas[coluna].apply(lambda x: trata_texto(x))

    for i, linha in df_vagas.iterrows():
        for coluna in colunas_tratar[2:]:
            df_vagas.loc[i, coluna] = trata_texto(linha[coluna])

    # Criando coluna com dados unidos
    for i, linha in df_vagas.iterrows():
        df_vagas.loc[i, 'feature'] = une_dados(linha, colunas_tratar)

    # Baixa o DataFrame tratado
    df_vagas.to_excel(r'files/vagas.xlsx', index = False, decode = 'utf-8')
    df_vagas.to_csv(r'files/vagas.csv', sep = ';')
