import psycopg2

print("🚀 Iniciando criação do banco OSSO Digital...")

conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="postgres",
    password="SUA_SENHA_AQUI"
)

conn.autocommit = True
cursor = conn.cursor()

try:
    cursor.execute("CREATE DATABASE ossodigital")
    print("✅ Banco ossodigital criado")
except:
    print("⚠ Banco já existe")

cursor.close()
conn.close()

conn = psycopg2.connect(
    host="localhost",
    database="ossodigital",
    user="postgres",
    password="SUA_SENHA_AQUI"
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id SERIAL PRIMARY KEY,
    nome TEXT,
    telefone TEXT,
    instagram TEXT,
    ideia TEXT,
    tamanho TEXT,
    local_corpo TEXT,
    valor_estimado INTEGER,
    status TEXT,
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS leads (
    id SERIAL PRIMARY KEY,
    nome TEXT,
    telefone TEXT,
    mensagem TEXT,
    origem TEXT,
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS pagamentos (
    id SERIAL PRIMARY KEY,
    cliente_id INTEGER,
    valor INTEGER,
    status TEXT,
    metodo TEXT,
    data_pagamento TIMESTAMP
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS agenda (
    id SERIAL PRIMARY KEY,
    cliente_id INTEGER,
    data_sessao TIMESTAMP,
    status TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS campanhas (
    id SERIAL PRIMARY KEY,
    nome TEXT,
    descricao TEXT,
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()

print("🔥 Estrutura OSSO Digital criada com sucesso!")

cursor.close()
conn.close()