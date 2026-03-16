from google.oauth2 import service_account
from googleapiclient.discovery import build
from datetime import datetime, timedelta

SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]
SERVICE_ACCOUNT_FILE = "credentials.json"


def verificar_disponibilidade():

    credentials = service_account.Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=SCOPES
    )

    service = build("calendar", "v3", credentials=credentials)

    now = datetime.utcnow()
    tomorrow = now + timedelta(days=1)

    events_result = service.events().list(
        calendarId="primary",
        timeMin=now.isoformat() + "Z",
        timeMax=tomorrow.isoformat() + "Z",
        singleEvents=True,
        orderBy="startTime"
    ).execute()

    events = events_result.get("items", [])

    ocupados = []

    for event in events:

        inicio = event["start"].get("dateTime")

        if inicio:
            hora = inicio[11:16]
            ocupados.append(hora)

    horarios = [
        "09:00",
        "10:00",
        "11:00",
        "12:00",
        "13:00",
        "14:00",
        "15:00",
        "16:00",
        "17:00",
        "18:00"
    ]

    livres = []

    for h in horarios:
        if h not in ocupados:
            livres.append(h)

    return livres