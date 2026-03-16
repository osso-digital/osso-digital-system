from fastapi import APIRouter
from google.oauth2 import service_account
from googleapiclient.discovery import build
from datetime import datetime, timedelta

router = APIRouter()

SCOPES = ["https://www.googleapis.com/auth/calendar"]
SERVICE_ACCOUNT_FILE = "credentials.json"


def conectar_google():

    credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=SCOPES
    )

    service = build("calendar", "v3", credentials=credentials)

    return service


@router.post("/agenda/google")
def criar_evento(cliente: str, data: str, hora: str):

    service = conectar_google()

    inicio = datetime.fromisoformat(f"{data}T{hora}:00")
    fim = inicio + timedelta(hours=2)

    evento = {
        "summary": f"Tattoo - {cliente}",
        "description": "Agendamento via WhatsApp",
        "start": {
            "dateTime": inicio.isoformat(),
            "timeZone": "America/Sao_Paulo"
        },
        "end": {
            "dateTime": fim.isoformat(),
            "timeZone": "America/Sao_Paulo"
        }
    }

    evento_criado = service.events().insert(
        calendarId="primary",
        body=evento
    ).execute()

    return {
        "status": "evento criado",
        "cliente": cliente,
        "data": data,
        "hora": hora,
        "evento_id": evento_criado["id"]
    }