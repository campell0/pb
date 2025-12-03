def carregar_produtos():
    produtos = []

    with open("produtos.csv", "r") as arquivo:
        for linha in arquivo:
            dados = linha.strip().split(",")
            produto = [int(dados[0]), dados[1], int(dados[2]), float(dados[3])]
            produtos.append(produto)

    return produtos


lista_produtos = carregar_produtos()
print(lista_produtos)