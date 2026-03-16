from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from backend.modules.agenda.agenda import router as agenda_router
from backend.modules.ai.agent import router as ai_router
from backend.modules.crm.leads import router as crm_router
from backend.modules.financeiro.financeiro import router as financeiro_router
from backend.modules.google_calendar.calendar import router as calendar_router
from backend.modules.marketing.marketing import router as marketing_router
from backend.modules.pagamentos.pagamentos import router as pagamentos_router
from backend.modules.termo.termo import router as termo_router
from backend.modules.whatsapp.webhook import router as whatsapp_router

app = FastAPI(
    title="OSSO Digital SaaS",
    version="1.0"
)

@app.get("/")
def home():
    return {"status": "OSSO DIGITAL ONLINE"}

app.include_router(agenda_router)
app.include_router(ai_router)
app.include_router(crm_router)
app.include_router(financeiro_router)
app.include_router(calendar_router)
app.include_router(marketing_router)
app.include_router(pagamentos_router)
app.include_router(termo_router)
app.include_router(whatsapp_router)
