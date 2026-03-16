import os

print("Criando OSSO Digital v3...")

pastas = [
"app",
"modules/crm",
"modules/agenda",
"modules/financeiro",
"modules/ia",
"modules/whatsapp",
"templates",
"static/css",
"static/js",
"scripts"
]

for p in pastas:
    os.makedirs(p, exist_ok=True)

# DATABASE

open("app/database.py","w").write("""

import sqlite3

def criar_banco():

    conn = sqlite3.connect("ossodigital.db")
    cursor = conn.cursor()

    cursor.execute(\"\"\"
    CREATE TABLE IF NOT EXISTS leads(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT,
    telefone TEXT,
    mensagem TEXT,
    status TEXT DEFAULT 'curioso',
    data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    \"\"\")

    cursor.execute(\"\"\"
    CREATE TABLE IF NOT EXISTS agenda(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente TEXT,
    data TEXT,
    horario TEXT,
    tatuagem TEXT
    )
    \"\"\")

    cursor.execute(\"\"\"
    CREATE TABLE IF NOT EXISTS financeiro(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente TEXT,
    valor REAL,
    tipo TEXT,
    data TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    \"\"\")

    conn.commit()
    conn.close()

""")

# CRM

open("modules/crm/leads.py","w").write("""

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

""")

# IA

open("modules/ia/agente.py","w").write("""

from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def responder_cliente(texto):

    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
        {"role":"system","content":"Você atende clientes de um estúdio de tatuagem."},
        {"role":"user","content":texto}
        ]
    )

    return resposta.choices[0].message.content

""")

# API

open("app/main.py","w").write("""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from app.database import criar_banco
from modules.crm.leads import salvar_lead
import sqlite3

app = FastAPI(title="OSSO Digital v3")

criar_banco()

@app.get("/")
def home():
    return {"status":"OSSO Digital SaaS rodando"}

@app.post("/lead")

def lead(nome:str,telefone:str,mensagem:str):

    salvar_lead(nome,telefone,mensagem)

    return {"status":"lead salvo"}

@app.get("/dashboard",response_class=HTMLResponse)

def dashboard():

    conn = sqlite3.connect("ossodigital.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM leads")

    leads = cursor.fetchall()

    html = "<h1>OSSO Digital Dashboard</h1><table border=1>"

    for l in leads:

        html += f"<tr><td>{l[1]}</td><td>{l[2]}</td><td>{l[3]}</td></tr>"

    html += "</table>"

    conn.close()

    return html

""")

print("OSSO Digital v3 criado com sucesso.")