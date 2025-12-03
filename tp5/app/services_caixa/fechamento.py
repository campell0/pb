from typing import List, Tuple
from models import Produto
from tabulate import tabulate

def resumo_caixa(totais: List[Tuple[int, float, int]]) -> None:
    """
    Exibe o resumo das vendas por cliente e o total do caixa.
    totais: lista de tuplas (numero_do_cliente, valor_total, total_itens)
    """
    print("\n=== RESUMO DO CAIXA ===")
    if not totais:
        print("Nenhuma venda registrada.")
        return

    tabela = []
    grand_total = 0.0
    total_itens_vendidos = 0
    for cliente, valor, itens in totais:
        tabela.append([f"Cliente {cliente}", f"R$ {valor:.2f}", f"{itens} itens"])
        grand_total += valor
        total_itens_vendidos += itens

    print(tabulate(tabela, headers=["Cliente", "Total da Venda", "Itens Vendidos"], tablefmt="grid"))
    print(f"\nTOTAL DE VENDAS: R$ {grand_total:.2f}")
    print(f"TOTAL DE ITENS VENDIDOS: {total_itens_vendidos}")

def produtos_sem_estoque(produtos: List[Produto]) -> None:
    """
    Exibe todos os produtos que estão com estoque zerado ou negativo.
    produtos: lista de objetos Produto
    """
    print("\n=== PRODUTOS SEM ESTOQUE ===")
    sem_estoque = [p for p in produtos if p.qtd <= 0]
    
    if not sem_estoque:
        print("Nenhum produto sem estoque.")
        return
    
    for p in sem_estoque:
        print(f"{p.id} - {p.nome} (estoque: {p.qtd})")
