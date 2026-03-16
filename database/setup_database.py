import sqlite3

conn = sqlite3.connect("ossodigital.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    telefone TEXT,
    instagram TEXT,
    email TEXT,
    ideia_tattoo TEXT,
    tamanho TEXT,
    local_corpo TEXT,
    valor_estimado REAL,
    status TEXT,
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS leads (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    telefone TEXT,
    mensagem TEXT,
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS pagamentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER,
    valor REAL,
    status TEXT,
    metodo TEXT,
    data_pagamento TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS agenda (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER,
    data_sessao TEXT,
    status TEXT
)
""")

conn.commit()
conn.close()

print("🔥 Banco OSSO Digital criado com sucesso")