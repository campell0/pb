from banco import SessionLocal, get_cliente_by_id
from models import Cliente, Compra, Item
from sqlalchemy import select, func, desc
from tabulate import tabulate
from datetime import datetime

def menu_clientes_com_compras():
    """Menu de opções para clientes com compras"""
    while True:
        print("\n" + "-" * 50)
        print("CLIENTES COM COMPRAS")
        print("-" * 50)
        print("1 - Consultar compras de um cliente")
        print("2 - Consultar detalhes de uma compra")
        print("3 - Clientes que mais compram")
        print("4 - Clientes que mais gastam")
        print("0 - Voltar")
        print("-" * 50)
        
        try:
            opcao = int(input("Escolha uma opção: ").strip())
        except ValueError:
            print("Opção inválida. Digite um número.")
            continue
        
        if opcao == 1:
            consultar_compras_cliente()
        elif opcao == 2:
            consultar_detalhes_compra()
        elif opcao == 3:
            clientes_mais_compram()
        elif opcao == 4:
            clientes_mais_gastam()
        elif opcao == 0:
            break
        else:
            print("Opção inválida.")

def consultar_compras_cliente():
    """Consulta todas as compras de um cliente, ordenadas por data/hora decrescente"""
    try:
        cliente_id = int(input("Digite o ID do cliente: ").strip())
    except ValueError:
        print("ID inválido.")
        return
    
    cliente = get_cliente_by_id(cliente_id)
    if not cliente:
        print(f"Cliente com ID {cliente_id} não encontrado.")
        return
    
    with SessionLocal() as session:
        stmt = select(Compra).where(Compra.id_cliente == cliente_id).order_by(desc(Compra.data_hora))
        compras = session.execute(stmt).scalars().all()
        
        if not compras:
            print(f"Cliente {cliente.nome} não possui compras registradas.")
            return
        
        print(f"\nCompras do cliente: {cliente.nome} (ID: {cliente.id})")
        print("-" * 70)
        tabela = []
        for compra in compras:
            total = sum(item.total for item in compra.itens)
            tabela.append([
                compra.id,
                compra.data_hora.strftime("%d/%m/%Y %H:%M:%S"),
                f"R$ {total:.2f}",
                len(compra.itens)
            ])
        
        print(tabulate(tabela, headers=["ID Compra", "Data/Hora", "Total", "Itens"], tablefmt="grid"))

def consultar_detalhes_compra():
    """Consulta detalhes de uma compra específica (exibe como nota fiscal)"""
    from comum import validar_entrada_inteira, exibir_nota_fiscal
    
    compra_id = validar_entrada_inteira("Digite o ID da compra: ")
    
    with SessionLocal() as session:
        compra = session.get(Compra, compra_id)
        if not compra:
            print(f"Compra com ID {compra_id} não encontrada.")
            return
        
        exibir_nota_fiscal(compra)

def clientes_mais_compram():
    """Lista clientes que mais compram (número de compras)"""
    with SessionLocal() as session:
        stmt = (
            select(
                Cliente.id,
                Cliente.nome,
                func.count(Compra.id).label('total_compras')
            )
            .join(Compra, Cliente.id == Compra.id_cliente)
            .group_by(Cliente.id, Cliente.nome)
            .order_by(desc('total_compras'))
        )
        resultados = session.execute(stmt).all()
        
        if not resultados:
            print("Nenhum cliente com compras encontrado.")
            return
        
        print("\nCLIENTES QUE MAIS COMPRAM")
        print("-" * 50)
        tabela = [[r.id, r.nome, r.total_compras] for r in resultados]
        print(tabulate(tabela, headers=["ID", "Cliente", "Total de Compras"], tablefmt="grid"))

def clientes_mais_gastam():
    """Lista clientes que mais gastam (soma dos valores totais)"""
    with SessionLocal() as session:
        stmt = (
            select(
                Cliente.id,
                Cliente.nome,
                func.sum(Item.quantidade * Item.preco).label('total_gasto')
            )
            .join(Compra, Cliente.id == Compra.id_cliente)
            .join(Item, Compra.id == Item.id_compra)
            .group_by(Cliente.id, Cliente.nome)
            .order_by(desc('total_gasto'))
        )
        resultados = session.execute(stmt).all()
        
        if not resultados:
            print("Nenhum cliente com compras encontrado.")
            return
        
        print("\nCLIENTES QUE MAIS GASTAM")
        print("-" * 50)
        tabela = [[r.id, r.nome, f"R$ {r.total_gasto:.2f}"] for r in resultados]
        print(tabulate(tabela, headers=["ID", "Cliente", "Total Gasto"], tablefmt="grid"))

def listar_clientes_sem_compras():
    """Lista todos os clientes que não realizaram compras"""
    with SessionLocal() as session:
        stmt = (
            select(Cliente)
            .where(~Cliente.id.in_(select(Compra.id_cliente).distinct()))
        )
        clientes = session.execute(stmt).scalars().all()
        
        if not clientes:
            print("Todos os clientes possuem compras registradas.")
            return
        
        print("\nCLIENTES SEM COMPRAS")
        print("-" * 50)
        tabela = [[c.id, c.nome] for c in clientes]
        print(tabulate(tabela, headers=["ID", "Cliente"], tablefmt="grid"))

