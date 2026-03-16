

import sqlite3

def salvar_lead(nome,telefone,mensagem):

    conn = sqlite3.connect("ossodigital.db")
    cursor = conn.cursor()

    cursor.execute(
    "INSERT INTO leads(nome,telefone,mensagem) VALUES(?,?,?)",
    (nome,telefone,mensagem)
    )

    conn.commit()
    conn.close()

