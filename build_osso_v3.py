import os

print("Criando OSSO Digital v3 SaaS...")

pastas = [

"backend",
"backend/modules",
"backend/modules/crm",
"backend/modules/agenda",
"backend/modules/financeiro",
"backend/modules/ia",
"backend/modules/whatsapp",

"frontend",

]

for p in pastas:
    os.makedirs(p, exist_ok=True)


# -------------------------
# DATABASE
# -------------------------

open("backend/database.py","w").write("""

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

""")


# -------------------------
# CRM
# -------------------------

open("backend/modules/crm/leads.py","w").write("""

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


# -------------------------
# IA AGENTE
# -------------------------

open("backend/modules/ia/agente.py","w").write("""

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


# -------------------------
# API
# -------------------------

open("backend/main.py","w").write("""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import criar_banco
from modules.crm.leads import salvar_lead
import sqlite3

app = FastAPI(title="OSSO Digital API")

criar_banco()

app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status":"OSSO Digital API rodando"}

@app.post("/lead")
def lead(nome:str,telefone:str,mensagem:str):

    salvar_lead(nome,telefone,mensagem)

    return {"status":"lead salvo"}

@app.get("/leads")

def listar_leads():

    conn = sqlite3.connect("ossodigital.db")
    cursor = conn.cursor()

    cursor.execute("SELECT nome,telefone,mensagem FROM leads")

    leads = cursor.fetchall()

    conn.close()

    lista = []

    for l in leads:

        lista.append({
        "nome":l[0],
        "telefone":l[1],
        "mensagem":l[2]
        })

    return lista

""")


# -------------------------
# FRONTEND DASHBOARD
# -------------------------

open("frontend/dashboard.html","w").write("""

<!DOCTYPE html>
<html>

<head>

<title>OSSO Digital</title>

<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">

<style>

body{
background:#0f172a;
color:white;
font-family:Arial;
}

.sidebar{
width:220px;
height:100vh;
background:#020617;
position:fixed;
padding:20px;
}

.logo{
font-size:22px;
color:#22c55e;
font-weight:bold;
margin-bottom:30px;
}

.menu a{
display:block;
color:#94a3b8;
margin-bottom:10px;
text-decoration:none;
}

.menu a:hover{
color:white;
}

.content{
margin-left:240px;
padding:40px;
}

.card{
background:#1e293b;
border:none;
}

</style>

</head>

<body>

<div class="sidebar">

<div class="logo">OSSO Digital</div>

<div class="menu">

<a href="#">Dashboard</a>
<a href="#">Leads</a>
<a href="#">Agenda</a>
<a href="#">Financeiro</a>

</div>

</div>

<div class="content">

<h2>Dashboard</h2>

<div class="row">

<div class="col-md-3">
<div class="card p-3">
<h6>Total Leads</h6>
<h3 id="total_leads">0</h3>
</div>
</div>

</div>

<br>

<table class="table table-dark table-striped">

<thead>
<tr>
<th>Nome</th>
<th>Telefone</th>
<th>Mensagem</th>
</tr>
</thead>

<tbody id="leads_table">

</tbody>

</table>

</div>

<script src="app.js"></script>

</body>
</html>

""")


# -------------------------
# FRONTEND JS
# -------------------------

open("frontend/app.js","w").write("""

async function carregarLeads(){

let res = await fetch("http://localhost:8000/leads")

let dados = await res.json()

document.getElementById("total_leads").innerText = dados.length

let html = ""

dados.forEach(l => {

html += `
<tr>
<td>${l.nome}</td>
<td>${l.telefone}</td>
<td>${l.mensagem}</td>
</tr>
`

})

document.getElementById("leads_table").innerHTML = html

}

carregarLeads()

""")


print("OSSO Digital v3 criado com sucesso")