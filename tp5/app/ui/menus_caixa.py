def mostrar_menu_inicial():
    print("\n=== CAIXA DO MERCADO ===")
    print("1 - Iniciar atendimento")
    print("2 - Fechar caixa e salvar estoque")
    print("0 - Sair sem salvar")

def escolher_opcao() -> int:
    try:
        return int(input("Escolha a opção: ").strip())
    except:
        return -1
