from services_caixa.produtos import carregar_produtos, salvar_produtos
from ui.menus_caixa import mostrar_menu_inicial, escolher_opcao
from services_caixa.atendimento import iniciar_atendimento
from services_caixa.fechamento import resumo_caixa, produtos_sem_estoque

from services_caixa.banco import (criar_tabelas, importar_produtos_csv, inserir_clientes_from_json)

try:
    from utils.scrape_produtos import gerar_produtos_csv
    SCRAPE_AVAILABLE = True
except Exception:
    SCRAPE_AVAILABLE = False

def preparar_ambiente():
    """
    Prepara o ambiente do sistema:
    1. Cria tabelas no banco
    2. Faz scraping e gera produtos.csv (sempre, conforme enunciado)
    3. Importa produtos.csv para o banco (substitui tabela)
    4. Carrega clientes do JSON
    """
    criar_tabelas()

    if SCRAPE_AVAILABLE:
        print("Gerando produtos.csv via scraping...")
        gerar_produtos_csv()
        print("Scraping finalizado.")
    else:
        print("Aviso: módulo de scraping não disponível.")

    
    try:
        importar_produtos_csv("produtos.csv")
        print("produtos.csv importado para o banco.")
    except Exception as e:
        print(f"Erro: falha ao importar CSV para DB: {e}")
        raise

    try:
        inserir_clientes_from_json("clientes.json")
        print("clientes.json carregado na tabela cliente (se vazio).")
    except Exception as e:
        print(f"Aviso: falha ao importar clientes.json: {e}")

def caixa_main():
    preparar_ambiente()

    produtos = carregar_produtos()
    print("Produtos carregados:")
    for p in produtos:
        print(p)

    cliente_num = 1
    totais = []

    while True:
        mostrar_menu_inicial()
        opc = escolher_opcao()

        if opc == 1:
            total, itens = iniciar_atendimento(produtos, cliente_num)
            totais.append((cliente_num, total, itens))
            cliente_num += 1
        elif opc == 2:
            print("Fechando caixa...")
            break
        elif opc == 0:
            print("Saindo sem salvar (os dados não serão persistidos).")
            return
        else:
            print("Opção inválida.")

    resumo_caixa(totais)
    produtos_sem_estoque(produtos)
    salvar_produtos(produtos)
    print("Produtos atualizados salvos em produtos.csv")
    print("Fim do sistema.")

if __name__ == "__main__":
    caixa_main()

#dsgsg