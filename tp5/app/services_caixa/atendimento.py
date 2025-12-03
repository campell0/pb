from typing import List, Tuple
from models import Produto
from tabulate import tabulate
import pandas as pd
from banco import get_cliente_by_id, criar_cliente_nome_auto, salvar_compra

def encontrar_produto(produtos: List[Produto], product_id: int) -> Tuple[int, Produto]:
    for i, p in enumerate(produtos):
        if p.id == product_id:
            return i, p
    return -1, None

def iniciar_atendimento(produtos: List[Produto], cliente_num: int) -> Tuple[float, int]:
    """
    Agora solicita id do cliente e cria novo cliente automaticamente se não existir.
    Agrupa os itens ao finalizar e aplica baixa no estoque apenas uma vez.
    """

    while True:
        try:
            entrada = input("ID do cliente (digite 0 para criar novo cliente): ").strip()
            if entrada == "":
                print("Informe um número inteiro (ou 0 para novo cliente).")
                continue
            cid = int(entrada)
            break
        except ValueError:
            print("ID inválido. Digite um número.")

    if cid == 0:
        cliente = criar_cliente_nome_auto()
        cid = cliente.id
        print(f"Novo cliente criado: {cliente.nome} (id={cliente.id})")
    else:
        cliente = get_cliente_by_id(cid)
        if cliente is None:
            cliente = criar_cliente_nome_auto()
            print(f"ID informado não estava cadastrado. Criado novo cliente: {cliente.nome} (id={cliente.id})")
            cid = cliente.id
        else:
            print(f"Atendendo {cliente.nome} (id={cliente.id})")

    print(f"\n--- Iniciando atendimento: Cliente {cid} ---")
    itens_raw = []  
    while True:
        cmd = input("Digite 'add' para adicionar item ou 'done' para finalizar: ").strip().lower()
        if cmd == "done":
            break
        if cmd != "add":
            print("Comando inválido. Use 'add' ou 'done'.")
            continue

        try:
            pid = int(input("ID do produto: ").strip())
        except ValueError:
            print("ID inválido.")
            continue

        idx, prod = encontrar_produto(produtos, pid)
        if prod is None:
            print("Erro: produto não cadastrado.")
            continue

        try:
            qtd = int(input("Quantidade: ").strip())
        except ValueError:
            print("Quantidade inválida.")
            continue

        if qtd <= 0:
            print("Erro: quantidade deve ser maior que zero.")
            continue

        unit_price = prod.preco
        total_item = unit_price * qtd
        itens_raw.append((prod.id, prod.nome, qtd, unit_price, total_item))
        print(f"Adicionado: {prod.nome} x{qtd} -> R$ {total_item:.2f}")

    if not itens_raw:
        print("Nenhum item comprado.")
        return 0.0, 0

    df = pd.DataFrame(itens_raw, columns=['id','nome','qtd','unit','total'])
    grouped = df.groupby(['id','nome'], as_index=False).agg({'qtd':'sum','unit':'first','total':'sum'})

    print("\n----- NOTA FISCAL -----")
    print(f"Cliente {cid}")
    tabela = []
    total_compra = 0.0
    for _, row in grouped.iterrows():
        tabela.append([int(row['id']), row['nome'], int(row['qtd']), f"R$ {row['unit']:.2f}", f"R$ {row['total']:.2f}"])
        total_compra += float(row['total'])

    print(tabulate(tabela, headers=["ID", "Produto", "Qtd", "Unit", "Total"], tablefmt="grid"))
    print(f"Itens (tipos): {len(grouped)}")
    print(f"TOTAL: R$ {total_compra:.2f}")
    print("-----------------------\n")

    total_itens = 0
    for _, row in grouped.iterrows():
        pid = int(row['id'])
        qtd_total = int(row['qtd'])
        total_itens += qtd_total  
        _, prod = encontrar_produto(produtos, pid)
        if prod:
            prod.baixa_estoque(qtd_total)
    
    try:
        compra = salvar_compra(cid, grouped)
        print(f"Compra registrada no banco (ID: {compra.id})")
    except Exception as e:
        print(f"Erro ao salvar compra no banco: {e}")

    return total_compra, total_itens