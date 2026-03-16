import os

estrutura = {
"api/leads.py": '''
from fastapi import APIRouter
from engine.lead_engine import processar_lead

router = APIRouter()

@router.post("/lead")
def novo_lead(nome: str, telefone: str, ideia: str):

    resultado = processar_lead(nome, telefone, ideia)

    return resultado
''',

"backend/database.py": '''
import sqlite3

DB_PATH = "ossodigital.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    return conn
''',

"backend/crm.py": '''
from backend.database import get_connection

def criar_cliente(nome, telefone, ideia):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO leads (nome, telefone, mensagem)
        VALUES (?, ?, ?)
    """,(nome, telefone, ideia))

    conn.commit()
    conn.close()

    return {
        "nome": nome,
        "telefone": telefone,
        "ideia": ideia
    }
''',

"engine/lead_engine.py": '''
from backend.crm import criar_cliente

def processar_lead(nome, telefone, ideia):

    cliente = criar_cliente(nome, telefone, ideia)

    resposta = f"""
Recebi sua ideia de tattoo:

{ideia}

Vou analisar e já te retorno com orçamento aproximado.
"""

    return {
        "cliente": cliente,
        "resposta": resposta
    }
''',

"main.py": '''
from fastapi import FastAPI
from api.leads import router as leads_router

app = FastAPI(title="OSSO Digital System")

app.include_router(leads_router)

@app.get("/")
def home():
    return {"status": "OSSO Digital System rodando"}
'''
}

pastas = [
"api",
"engine",
"backend"
]

print("Criando pastas...")

for pasta in pastas:
    os.makedirs(pasta, exist_ok=True)

print("Criando arquivos...")

for caminho,conteudo in estrutura.items():

    pasta = os.path.dirname(caminho)
    os.makedirs(pasta,exist_ok=True)

    with open(caminho,"w",encoding="utf8") as f:
        f.write(conteudo)

print("✔ Refatoração profissional aplicada")