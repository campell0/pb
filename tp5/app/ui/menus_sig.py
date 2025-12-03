from main.sig_main import clientes
from main.sig_main import produtos
from main.sig_main import excel_loader

def menu_principal_sig():
    """Menu principal do SIG"""
    while True:
        print("\n" + "=" * 50)
        print("MENU PRINCIPAL - SIG")
        print("=" * 50)
        print("1 - Clientes")
        print("2 - Produtos")
        print("3 - Carregar dados do Excel")
        print("0 - Sair")
        print("=" * 50)
        
        try:
            opcao = int(input("Escolha uma opção: ").strip())
        except ValueError:
            print("Opção inválida. Digite um número.")
            continue
        
        if opcao == 1:
            menu_clientes()
        elif opcao == 2:
            menu_produtos()
        elif opcao == 3:
            excel_loader.carregar_excel()
        elif opcao == 0:
            print("Saindo do SIG...")
            break
        else:
            print("Opção inválida.")

def menu_clientes():
    """Menu de opções de clientes"""
    while True:
        print("\n" + "-" * 50)
        print("MENU CLIENTES")
        print("-" * 50)
        print("1 - Clientes com compras")
        print("2 - Clientes sem compras")
        print("0 - Voltar")
        print("-" * 50)
        
        try:
            opcao = int(input("Escolha uma opção: ").strip())
        except ValueError:
            print("Opção inválida. Digite um número.")
            continue
        
        if opcao == 1:
            clientes.menu_clientes_com_compras()
        elif opcao == 2:
            clientes.listar_clientes_sem_compras()
        elif opcao == 0:
            break
        else:
            print("Opção inválida.")

def menu_produtos():
    """Menu de opções de produtos"""
    while True:
        print("\n" + "-" * 50)
        print("MENU PRODUTOS")
        print("-" * 50)
        print("1 - Cadastrar produto")
        print("2 - Consultar produto")
        print("3 - Alterar produto")
        print("4 - Excluir produto")
        print("5 - Consultas")
        print("0 - Voltar")
        print("-" * 50)
        
        try:
            opcao = int(input("Escolha uma opção: ").strip())
        except ValueError:
            print("Opção inválida. Digite um número.")
            continue
        
        if opcao == 1:
            produtos.cadastrar_produto()
        elif opcao == 2:
            produtos.consultar_produto()
        elif opcao == 3:
            produtos.alterar_produto()
        elif opcao == 4:
            produtos.excluir_produto()
        elif opcao == 5:
            produtos.menu_consultas()
        elif opcao == 0:
            break
        else:
            print("Opção inválida.")
