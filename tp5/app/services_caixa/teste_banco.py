import sqlite3

conn = sqlite3.connect("mercado.db")
cursor = conn.cursor()

print("Testando se a tabela 'produtos' existe...")
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='produtos'")
tabela = cursor.fetchone()
print("→", tabela)

print("\n Lendo todos os produtos salvos no banco...")
cursor.execute("SELECT * FROM produtos")
produtos = cursor.fetchall()
print("→", produtos)

conn.close()
