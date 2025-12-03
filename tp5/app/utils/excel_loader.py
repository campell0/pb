import pandas as pd
from banco import SessionLocal
from models import Fornecedor, Produto
from sqlalchemy import select

def carregar_excel():
    """Carrega dados do Excel (fornecedores e produtos-fornecedores)"""
    try:
        arquivo = input("Digite o caminho do arquivo Excel: ").strip()
        if not arquivo:
            print("Caminho do arquivo não pode ser vazio.")
            return
        
        df_fornecedores = pd.read_excel(arquivo, sheet_name='fornecedores')
        df_produtos_fornecedores = pd.read_excel(arquivo, sheet_name='produtos-fornecedores')
        
        carregar_fornecedores(df_fornecedores)
        
        carregar_produtos_fornecedores(df_produtos_fornecedores)
        
        print("\nDados do Excel carregados com sucesso!")
        
    except FileNotFoundError:
        print(f"Arquivo '{arquivo}' não encontrado.")
    except ValueError as e:
        print(f"Erro ao ler arquivo Excel: {e}")
    except Exception as e:
        print(f"Erro ao carregar dados: {e}")

def carregar_fornecedores(df: pd.DataFrame):
    """Carrega fornecedores da aba 'fornecedores'"""
    if 'nome' not in df.columns:
        raise ValueError("Aba 'fornecedores' deve ter coluna 'nome'")
    
    with SessionLocal() as session:
        stmt = select(Fornecedor)
        fornecedores = session.execute(stmt).scalars().all()
        fornecedores_existentes = {f.nome: f for f in fornecedores}
        
        novos = 0
        for _, row in df.iterrows():
            nome = str(row['nome']).strip()
            if not nome:
                continue
            
            if nome not in fornecedores_existentes:
                fornecedor = Fornecedor(nome=nome)
                session.add(fornecedor)
                novos += 1
        
        session.commit()
        print(f"Fornecedores: {novos} novos cadastrados.")

def carregar_produtos_fornecedores(df: pd.DataFrame):
    """Carrega relação produtos-fornecedores da aba 'produtos-fornecedores'"""
    if 'id_produto' not in df.columns or 'id_fornecedor' not in df.columns:
        raise ValueError("Aba 'produtos-fornecedores' deve ter colunas 'id_produto' e 'id_fornecedor'")
    
    with SessionLocal() as session:
        associacoes = 0
        for _, row in df.iterrows():
            try:
                produto_id = int(row['id_produto'])
                fornecedor_id = int(row['id_fornecedor'])
            except (ValueError, KeyError):
                continue
            
            produto = session.get(Produto, produto_id)
            fornecedor = session.get(Fornecedor, fornecedor_id)
            
            if not produto:
                print(f"Aviso: Produto ID {produto_id} não encontrado.")
                continue
            if not fornecedor:
                print(f"Aviso: Fornecedor ID {fornecedor_id} não encontrado.")
                continue
            
            if fornecedor not in produto.fornecedores:
                produto.fornecedores.append(fornecedor)
                associacoes += 1
        
        session.commit()
        print(f"Associações produtos-fornecedores: {associacoes} novas associações criadas.")

