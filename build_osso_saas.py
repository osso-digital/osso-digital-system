import os

print("Criando OSSO Digital SaaS...")

pastas = [
    "backend",
    "ia",
    "engine",
    "dashboard",
    "whatsapp",
    "agenda",
    "financeiro",
    "templates",
    "static"
]

for p in pastas:
    os.makedirs(p, exist_ok=True)

# =========================
# IA ATENDENTE
# =========================

open("ia/ai_agent.py","w").write("""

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

# =========================
# MOTOR DE ORÇAMENTO
# =========================

open("engine/orcamento.py","w").write("""

def calcular_orcamento(texto):

    preco = 200

    if "costela" in texto:
        preco += 150

    if "colorida" in texto:
        preco += 200

    if "fechamento" in texto:
        preco += 800

    return preco

""")

# =========================
# CRM
# =========================

open("backend/crm.py","w").write("""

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

# =========================
# BANCO
# =========================

open("backend/database.py","w").write("""

import sqlite3

def criar_banco():

    conn = sqlite3.connect("ossodigital.db")
    cursor = conn.cursor()

    cursor.execute(
    \"\"\"
    CREATE TABLE IF NOT EXISTS leads(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        telefone TEXT,
        mensagem TEXT,
        data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    \"\"\"
    )

    cursor.execute(
    \"\"\"
    CREATE TABLE IF NOT EXISTS agenda(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente TEXT,
        data TEXT,
        horario TEXT,
        tatuagem TEXT
    )
    \"\"\"
    )

    conn.commit()
    conn.close()

""")

# =========================
# DASHBOARD HTML
# =========================

open("templates/dashboard.html","w").write("""

<html>

<head>

<style>

body{
background:#0f172a;
color:white;
font-family:Arial;
padding:40px;
}

table{
width:100%;
border-collapse:collapse;
}

th{
background:#020617;
padding:12px;
}

td{
padding:12px;
border-bottom:1px solid #334155;
}

</style>

</head>

<body>

<h1>OSSO Digital Dashboard</h1>

<table>

<tr>
<th>ID</th>
<th>Nome</th>
<th>Telefone</th>
<th>Mensagem</th>
</tr>

{% for lead in leads %}

<tr>
<td>{{lead[0]}}</td>
<td>{{lead[1]}}</td>
<td>{{lead[2]}}</td>
<td>{{lead[3]}}</td>
</tr>

{% endfor %}

</table>

</body>
</html>

""")

# =========================
# WHATSAPP MOCK
# =========================

open("whatsapp/webhook.py","w").write("""

def receber_mensagem(mensagem):

    print("Mensagem recebida:",mensagem)

""")

# =========================
# API PRINCIPAL
# =========================

open("main.py","w").write("""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from backend.database import criar_banco
from backend.crm import salvar_lead
import sqlite3

app = FastAPI()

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

    html = "<h1>Leads</h1><table border=1>"

    for l in leads:

        html += f"<tr><td>{l[1]}</td><td>{l[2]}</td><td>{l[3]}</td></tr>"

    html += "</table>"

    conn.close()

    return html

""")

print("OSSO Digital SaaS criado.")