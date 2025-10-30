import sqlite3
from collections import Counter

# Abrir conexão com banco de dados
con = sqlite3.connect("estoque.db")
cur = con.cursor()

# Criar tabela 
cur.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT UNIQUE NOT NULL,
        quantidade INTEGER NOT NULL,
        preco REAL NOT NULL
    )
""")
con.commit()

def cadastrar_produto():
    nome = input("Nome do produto: ").strip()
    if not nome:
        print("Nome não pode ser vazio.")
        return
    try:
        quantidade = int(input("Quantidade: "))
        preco = float(input("Preço: "))
    except ValueError:
        print("Quantidade e preço devem ser números válidos.")
        return
    try:
        cur.execute("INSERT INTO produtos (nome, quantidade, preco) VALUES (?, ?, ?)", (nome, quantidade, preco))
        con.commit()
        print("Produto cadastrado com sucesso!")
    except sqlite3.IntegrityError:
        print("Produto já existe no banco.")



#listar os produtos cadastrados

def listar_produtos():
    cur.execute("SELECT nome, quantidade, preco FROM produtos")
    produtos = cur.fetchall()
    if not produtos:
        print("Nenhum produto cadastrado.")
        return
    print("\n--- Produtos ---")
    for i, (nome, quantidade, preco) in enumerate(produtos, 1):
        print(f"{i}. {nome} | Quantidade: {quantidade} | Preço: R${preco:.2f}")
    print("--------------\n")

    #atualizar os produtos
def atualizar_produto():
    nome = input("Nome do produto para atualizar: ").strip()
    cur.execute("SELECT * FROM produtos WHERE nome = ?", (nome,))
    produto = cur.fetchone()
    if not produto:
        print("Produto não encontrado.")
        return
    try:
        quantidade = int(input("Nova quantidade: "))
        preco = float(input("Novo preço: "))
        cur.execute("UPDATE produtos SET quantidade = ?, preco = ? WHERE nome = ?", (quantidade, preco, nome))
        con.commit()
        print("Produto atualizado!")
    except ValueError:
        print("Quantidade e preço inválidos.")

#deletar produtos
def deletar_produto():
    nome = input("Nome do produto para deletar: ").strip()
    cur.execute("DELETE FROM produtos WHERE nome = ?", (nome,))
    if cur.rowcount == 0:
        print("Produto não encontrado.")
    else:
        con.commit()
        print("Produto deletado com sucesso.")

# essa parte vai servir para contar produtos que  foram cadastrados no banco de dados e quantos ha em estoque
def contar_produtos():
    cur.execute("SELECT nome FROM produtos")
    nomes = [row[0] for row in cur.fetchall()]
    if not nomes:
        print("Nenhum produto para contar.")
        return
    contagem = Counter(nomes)
    print("\n--- Contagem de Produtos ---")
    for nome, total in contagem.items():
        print(f"{nome}: {total}")
    print("----------------------------\n")


#essa parte  que vai apresentar o menu no terminal
def menu():
    while True:
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Atualizar produto")
        print("4 - Deletar produto")
        print("5 - Contar produtos")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_produto()
        elif opcao == "2":
            listar_produtos()
        elif opcao == "3":
            atualizar_produto()
        elif opcao == "4":
            deletar_produto()
        elif opcao == "5":
            contar_produtos()
        elif opcao == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "_main_":
    menu()
    con.close()