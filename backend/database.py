

import sqlite3

def criar_banco():

    conn = sqlite3.connect("ossodigital.db")
    cursor = conn.cursor()

    cursor.execute(
    '''
    CREATE TABLE IF NOT EXISTS leads(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    telefone TEXT,
    mensagem TEXT,
    status TEXT DEFAULT 'curioso',
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    '''
    )

    cursor.execute(
    '''
    CREATE TABLE IF NOT EXISTS agenda(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente TEXT,
    data TEXT,
    horario TEXT,
    tatuagem TEXT
    )
    '''
    )

    cursor.execute(
    '''
    CREATE TABLE IF NOT EXISTS financeiro(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente TEXT,
    valor REAL,
    tipo TEXT,
    data TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    '''
    )

    conn.commit()
    conn.close()

