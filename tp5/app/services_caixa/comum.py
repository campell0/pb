
from tabulate import tabulate
from models import Compra

def exibir_nota_fiscal(compra: Compra):
    """
    Exibe uma nota fiscal formatada para uma compra.
    Função compartilhada entre caixa e SIG.
    """
    cliente = compra.cliente
    print("\n" + "=" * 70)
    print("NOTA FISCAL")
    print("=" * 70)
    print(f"Compra ID: {compra.id}")
    print(f"Cliente: {cliente.nome} (ID: {cliente.id})")
    print(f"Data/Hora: {compra.data_hora.strftime('%d/%m/%Y %H:%M:%S')}")
    print("-" * 70)
    
    tabela = []
    total_compra = 0.0
    for item in compra.itens:
        produto = item.produto
        total_item = item.total
        total_compra += total_item
        tabela.append([
            produto.id,
            produto.nome,
            item.quantidade,
            f"R$ {item.preco:.2f}",
            f"R$ {total_item:.2f}"
        ])
    
    print(tabulate(tabela, headers=["ID", "Produto", "Qtd", "Unit", "Total"], tablefmt="grid"))
    print("-" * 70)
    print(f"TOTAL: R$ {total_compra:.2f}")
    print("=" * 70)

def validar_entrada_inteira(mensagem: str, valor_min: int = None, valor_max: int = None) -> int:
    """
    Valida entrada de um número inteiro.
    Função compartilhada para tratamento de erros de entrada.
    """
    while True:
        try:
            valor = int(input(mensagem).strip())
            if valor_min is not None and valor < valor_min:
                print(f"Valor deve ser >= {valor_min}")
                continue
            if valor_max is not None and valor > valor_max:
                print(f"Valor deve ser <= {valor_max}")
                continue
            return valor
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")

def validar_entrada_float(mensagem: str, valor_min: float = None, valor_max: float = None) -> float:
    """
    Valida entrada de um número float.
    Função compartilhada para tratamento de erros de entrada.
    """
    while True:
        try:
            valor = float(input(mensagem).strip())
            if valor_min is not None and valor < valor_min:
                print(f"Valor deve ser >= {valor_min}")
                continue
            if valor_max is not None and valor > valor_max:
                print(f"Valor deve ser <= {valor_max}")
                continue
            return valor
        except ValueError:
            print("Valor inválido. Digite um número.")

