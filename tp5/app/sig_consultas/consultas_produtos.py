from banco import SessionLocal, listar_todos_produtos
from models import Produto, Fornecedor, Item, Compra
from sqlalchemy import select, func, desc
from tabulate import tabulate

def cadastrar_produto():
    """Cadastra um novo produto e associa fornecedores"""
    try:
        produto_id = int(input("ID do produto: ").strip())
        nome = input("Nome do produto: ").strip()
        qtd = int(input("Quantidade em estoque: ").strip())
        preco = float(input("Preço: ").strip())
    except ValueError:
        print("Dados inválidos.")
        return
    
    if not nome:
        print("Nome do produto não pode ser vazio.")
        return
    
    with SessionLocal() as session:
        produto_existente = session.get(Produto, produto_id)
        if produto_existente:
            print(f"Produto com ID {produto_id} já existe.")
            return
        
        produto = Produto(id=produto_id, nome=nome, qtd=qtd, preco=preco)
        session.add(produto)
        session.flush()
        
        associar_fornecedores(session, produto)
        
        session.commit()
        print(f"Produto {nome} cadastrado com sucesso!")

def consultar_produto():
    """Consulta um produto por ID"""
    try:
        produto_id = int(input("Digite o ID do produto: ").strip())
    except ValueError:
        print("ID inválido.")
        return
    
    with SessionLocal() as session:
        produto = session.get(Produto, produto_id)
        if not produto:
            print(f"Produto com ID {produto_id} não encontrado.")
            return
        
        print("\n" + "-" * 50)
        print(f"ID: {produto.id}")
        print(f"Nome: {produto.nome}")
        print(f"Estoque: {produto.qtd}")
        print(f"Preço: R$ {produto.preco:.2f}")
        
        if produto.fornecedores:
            print("Fornecedores:")
            for fornecedor in produto.fornecedores:
                print(f"  - {fornecedor.nome} (ID: {fornecedor.id})")
        else:
            print("Fornecedores: Nenhum")
        print("-" * 50)

def alterar_produto():
    """Altera um produto existente"""
    try:
        produto_id = int(input("Digite o ID do produto a alterar: ").strip())
    except ValueError:
        print("ID inválido.")
        return
    
    with SessionLocal() as session:
        produto = session.get(Produto, produto_id)
        if not produto:
            print(f"Produto com ID {produto_id} não encontrado.")
            return
        
        print(f"\nProduto atual: {produto.nome}")
        print("Deixe em branco para manter o valor atual.")
        
        nome = input(f"Nome [{produto.nome}]: ").strip()
        if nome:
            produto.nome = nome
        
        try:
            qtd_str = input(f"Quantidade [{produto.qtd}]: ").strip()
            if qtd_str:
                produto.qtd = int(qtd_str)
        except ValueError:
            print("Quantidade inválida, mantendo valor atual.")
        
        try:
            preco_str = input(f"Preço [R$ {produto.preco:.2f}]: ").strip()
            if preco_str:
                produto.preco = float(preco_str)
        except ValueError:
            print("Preço inválido, mantendo valor atual.")
        
        associar_fornecedores(session, produto)
        
        session.commit()
        print("Produto alterado com sucesso!")

def excluir_produto():
    """Exclui um produto"""
    try:
        produto_id = int(input("Digite o ID do produto a excluir: ").strip())
    except ValueError:
        print("ID inválido.")
        return
    
    with SessionLocal() as session:
        produto = session.get(Produto, produto_id)
        if not produto:
            print(f"Produto com ID {produto_id} não encontrado.")
            return
        
        stmt = select(Item).where(Item.id_produto == produto_id)
        itens = session.execute(stmt).scalars().first()
        if itens:
            print("Não é possível excluir produto que possui itens de compra associados.")
            return
        
        confirmacao = input(f"Tem certeza que deseja excluir '{produto.nome}'? (s/n): ").strip().lower()
        if confirmacao != 's':
            print("Exclusão cancelada.")
            return
        
        session.delete(produto)
        session.commit()
        print("Produto excluído com sucesso!")

def associar_fornecedores(session, produto):
    """Associa fornecedores a um produto"""
    print("\nAssociar fornecedores (deixe em branco para pular):")
    fornecedores_ids = []
    while True:
        try:
            fornecedor_id_str = input("ID do fornecedor (ou 'done' para finalizar): ").strip()
            if fornecedor_id_str.lower() == 'done':
                break
            if not fornecedor_id_str:
                break
            fornecedor_id = int(fornecedor_id_str)
            fornecedor = session.get(Fornecedor, fornecedor_id)
            if not fornecedor:
                print(f"Fornecedor com ID {fornecedor_id} não encontrado.")
                continue
            if fornecedor_id not in fornecedores_ids:
                fornecedores_ids.append(fornecedor_id)
                print(f"Fornecedor {fornecedor.nome} adicionado.")
        except ValueError:
            print("ID inválido.")
    
    if fornecedores_ids:
        fornecedores = [session.get(Fornecedor, fid) for fid in fornecedores_ids]
        produto.fornecedores = fornecedores

def menu_consultas():
    """Menu de consultas de produtos"""
    while True:
        print("\n" + "-" * 50)
        print("CONSULTAS DE PRODUTOS")
        print("-" * 50)
        print("1 - Produtos mais vendidos")
        print("2 - Produtos menos vendidos")
        print("3 - Produtos com estoque baixo")
        print("4 - Fornecedores de um produto")
        print("0 - Voltar")
        print("-" * 50)
        
        try:
            opcao = int(input("Escolha uma opção: ").strip())
        except ValueError:
            print("Opção inválida. Digite um número.")
            continue
        
        if opcao == 1:
            produtos_mais_vendidos()
        elif opcao == 2:
            produtos_menos_vendidos()
        elif opcao == 3:
            produtos_estoque_baixo()
        elif opcao == 4:
            fornecedores_produto()
        elif opcao == 0:
            break
        else:
            print("Opção inválida.")

def produtos_mais_vendidos():
    """Lista produtos mais vendidos"""
    with SessionLocal() as session:
        stmt = (
            select(
                Produto.id,
                Produto.nome,
                func.sum(Item.quantidade).label('total_vendido')
            )
            .join(Item, Produto.id == Item.id_produto)
            .group_by(Produto.id, Produto.nome)
            .order_by(desc('total_vendido'))
        )
        resultados = session.execute(stmt).all()
        
        if not resultados:
            print("Nenhum produto vendido encontrado.")
            return
        
        print("\nPRODUTOS MAIS VENDIDOS")
        print("-" * 50)
        tabela = [[r.id, r.nome, r.total_vendido] for r in resultados]
        print(tabulate(tabela, headers=["ID", "Produto", "Total Vendido"], tablefmt="grid"))

def produtos_menos_vendidos():
    """Lista produtos menos vendidos"""
    with SessionLocal() as session:
        stmt = (
            select(
                Produto.id,
                Produto.nome,
                func.coalesce(func.sum(Item.quantidade), 0).label('total_vendido')
            )
            .outerjoin(Item, Produto.id == Item.id_produto)
            .group_by(Produto.id, Produto.nome)
            .order_by('total_vendido')
        )
        resultados = session.execute(stmt).all()
        
        if not resultados:
            print("Nenhum produto encontrado.")
            return
        
        print("\nPRODUTOS MENOS VENDIDOS")
        print("-" * 50)
        tabela = [[r.id, r.nome, r.total_vendido] for r in resultados]
        print(tabulate(tabela, headers=["ID", "Produto", "Total Vendido"], tablefmt="grid"))

def produtos_estoque_baixo():
    """Lista produtos com estoque abaixo de um parâmetro"""
    try:
        limite = int(input("Digite o limite de estoque: ").strip())
    except ValueError:
        print("Limite inválido.")
        return
    
    with SessionLocal() as session:
        stmt = select(Produto).where(Produto.qtd <= limite).order_by(Produto.qtd)
        produtos = session.execute(stmt).scalars().all()
        
        if not produtos:
            print(f"Nenhum produto com estoque <= {limite} encontrado.")
            return
        
        print(f"\nPRODUTOS COM ESTOQUE <= {limite}")
        print("-" * 50)
        tabela = [[p.id, p.nome, p.qtd, f"R$ {p.preco:.2f}"] for p in produtos]
        print(tabulate(tabela, headers=["ID", "Produto", "Estoque", "Preço"], tablefmt="grid"))

def fornecedores_produto():
    """Lista fornecedores de um produto"""
    try:
        produto_id = int(input("Digite o ID do produto: ").strip())
    except ValueError:
        print("ID inválido.")
        return
    
    with SessionLocal() as session:
        produto = session.get(Produto, produto_id)
        if not produto:
            print(f"Produto com ID {produto_id} não encontrado.")
            return
        
        if not produto.fornecedores:
            print(f"Produto '{produto.nome}' não possui fornecedores cadastrados.")
            return
        
        print(f"\nFORNECEDORES DO PRODUTO: {produto.nome}")
        print("-" * 50)
        tabela = [[f.id, f.nome] for f in produto.fornecedores]
        print(tabulate(tabela, headers=["ID", "Fornecedor"], tablefmt="grid"))

