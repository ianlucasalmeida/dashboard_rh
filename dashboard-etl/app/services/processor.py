# app/services/processor.py
import pandas as pd
from io import BytesIO

def process_workforce_csv(file_bytes: bytes, filename: str) -> dict:
    """
    Processa o CSV de Workforce (Headcount, Custos, Turnover).
    """
    try:
        # Carrega o CSV em memória utilizando o BytesIO
        df = pd.read_csv(BytesIO(file_bytes), sep=';', encoding='utf-8')
        
        # 1. Mapeamento e Padronização de Colunas
        # Exemplo: Transformando colunas do sistema legado para o padrão do nosso BD
        colunas_padrao = {
            'Matricula': 'id_colaborador',
            'Nome Completo': 'nome',
            'Dir': 'diretoria',
            'Depto': 'departamento',
            'Salario_Base': 'custo_folha',
            'Data_Demissao': 'data_desligamento'
        }
        df.rename(columns=colunas_padrao, inplace=True)
        
        # 2. Tratamento de Dados & Regras de Negócio
        # Preencher custos nulos com 0
        if 'custo_folha' in df.columns:
            df['custo_folha'] = df['custo_folha'].fillna(0)
            
        # Criar flag de ativo/inativo baseado na data de desligamento
        if 'data_desligamento' in df.columns:
            df['is_ativo'] = df['data_desligamento'].isna()
            
        # 3. Qualidade dos Dados (Métricas para o Dashboard do ETL)
        total_linhas = len(df)
        linhas_validas = df['id_colaborador'].notna().sum()
        erros_encontrados = total_linhas - linhas_validas
        
        # Aqui no futuro entrará o código do SQLAlchemy para inserir no Azure SQL:
        # df.to_sql('Workforce', con=engine, if_exists='append', index=False)

        return {
            "status": "sucesso",
            "arquivo": filename,
            "linhas_processadas": int(total_linhas),
            "linhas_inseridas": int(linhas_validas),
            "erros": int(erros_encontrados)
        }

    except Exception as e:
        return {
            "status": "erro",
            "arquivo": filename,
            "mensagem": str(e)
        }