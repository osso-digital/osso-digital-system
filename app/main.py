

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

