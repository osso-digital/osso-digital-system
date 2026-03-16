from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.database import criar_banco
from backend.modules.crm.leads import salvar_lead
import sqlite3

app = FastAPI(title="OSSO DIGITAL SYSTEM API")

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
    return {"status": "OSSO Digital API rodando"}

@app.post("/lead")
def lead(nome: str, telefone: str, mensagem: str):

    salvar_lead(nome, telefone, mensagem)

    return {"status": "lead salvo"}


@app.get("/leads")
def listar_leads():

    conn = sqlite3.connect("ossodigital.db")
    cursor = conn.cursor()

    cursor.execute("SELECT nome,telefone,mensagem FROM leads ORDER BY id DESC")

    leads = cursor.fetchall()

    conn.close()

    lista = []

    for l in leads:
        lista.append({
            "nome": l[0],
            "telefone": l[1],
            "mensagem": l[2]
        })

    return lista

from backend.modules.whatsapp.webhook import router as whatsapp_router

app.include_router(whatsapp_router)

from backend.modules.agenda.agenda import router as agenda_router

from backend.modules.financeiro.financeiro import router as financeiro_router

from backend.modules.termo.termo import router as termo_router

app.include_router(agenda_router)

app.include_router(financeiro_router)

app.include_router(termo_router)

from backend.modules.pagamentos.pagamentos import router as pagamentos_router

from backend.modules.google_calendar.calendar import router as calendar_router

from backend.modules.ai.agent import router as ai_router

from backend.modules.marketing.marketing import router as marketing_router

app.include_router(pagamentos_router)

app.include_router(calendar_router)

app.include_router(ai_router)

app.include_router(marketing_router)
