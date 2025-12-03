from ui.menus_sig import menu_principal_sig
from services_caixa.banco import criar_tabelas

def main():

    criar_tabelas()
    
    print("=" * 50)
    print("SIG - Sistema de Informações Gerenciais")
    print("=" * 50)
    menu_principal_sig()

if __name__ == "__main__":
    main()