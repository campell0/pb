import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

URL = "https://pedrovncs.github.io/lindosprecos/produtos.html"
CSV_PATH = "produtos.csv"

def gerar_produtos_csv():
    """
    Realiza web scraping da página e gera produtos.csv com formato:
    id, nome, qtd, preco
    
    Se produtos.csv já existe, preserva os estoques (qtd) existentes
    e atualiza apenas nomes e preços do scraping.
    """
    estoques_existentes = {}
    if os.path.exists(CSV_PATH):
        try:
            df_existente = pd.read_csv(CSV_PATH, header=None, names=['id', 'nome', 'qtd', 'preco'])
            estoques_existentes = dict(zip(df_existente['id'], df_existente['qtd']))
            print(f"CSV existente encontrado. Preservando estoques de {len(estoques_existentes)} produtos.")
        except Exception as e:
            print(f"Aviso: não foi possível ler CSV existente: {e}")
    
    print("Baixando página...")
    resp = requests.get(URL)

    if resp.status_code != 200:
        print(f"Erro ao acessar página: {resp.status_code}")
        if os.path.exists(CSV_PATH):
            print("Mantendo produtos.csv existente.")
            return
        raise Exception(f"Não foi possível acessar a página e produtos.csv não existe.")

    soup = BeautifulSoup(resp.text, "lxml")

    produtos_cards = soup.find_all("a", class_="product-image-container")

    if not produtos_cards:
        print("Nenhum produto encontrado no HTML.")
        if os.path.exists(CSV_PATH):
            print("Mantendo produtos.csv existente.")
            return
        raise Exception("Nenhum produto encontrado no HTML e produtos.csv não existe.")

    lista_produtos = []

    for idx, card in enumerate(produtos_cards, start=1):
        nome = card.get("title", "").strip()

        price_tag = card.find_next("p", class_="card-price")

        if price_tag:
            preco_raw = price_tag.get("data-preco", "").strip()
        else:
            preco_raw = ""

        preco = preco_raw.replace("R$", "").replace("\xa0", "").strip().replace(",", ".")

        
        qtd = estoques_existentes.get(idx, 10)

        lista_produtos.append({
            "id": idx,
            "nome": nome,
            "qtd": int(qtd),
            "preco": float(preco) if preco else 0.0
        })

    df = pd.DataFrame(lista_produtos)

    df.to_csv(CSV_PATH, index=False, header=False, encoding="utf-8")

    print("Scraping finalizado! Arquivo produtos.csv atualizado com sucesso.")

if __name__ == "__main__":
    gerar_produtos_csv()
