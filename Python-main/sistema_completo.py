import sqlite3

# 1. Conectar ao banco de dados
conn = sqlite3.connect('estoque_desafio.db')
cursor = conn.cursor()

# 2. Criar a tabela 'produtos'
cursor.execute('''
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        categoria TEXT,
        preco REAL NOT NULL
    )
''')
conn.commit()

# 3. Inserir três novos registros de produtos
produtos_para_inserir = [
    ('Teclado Mecânico', 'Periféricos', 250.00),
    ('Mouse Gamer', 'Periféricos', 120.50),
    ('Monitor Ultrawide', 'Monitores', 1800.00)
]
cursor.executemany("INSERT INTO produtos (nome, categoria, preco) VALUES (?, ?, ?)", produtos_para_inserir)
conn.commit()

# 4. Recuperar e exibir todos os produtos
print("Produtos cadastrados:")
cursor.execute("SELECT * FROM produtos")
for produto in cursor.fetchall():
    print(produto)

# 5. Atualizar o preço de um produto
cursor.execute("UPDATE produtos SET preco = ? WHERE nome = ?", (135.99, 'Mouse Gamer'))
conn.commit()

# Exibir novamente para confirmar a atualização
print("\nProdutos após atualização:")
cursor.execute("SELECT * FROM produtos")
for produto in cursor.fetchall():
    print(produto)

# Fechar a conexão
conn.close()