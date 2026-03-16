from fastapi import APIRouter, Request, Response
import requests
import os

router = APIRouter()

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")
WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
PHONE_ID = os.getenv("WHATSAPP_PHONE_ID")


@router.get("/webhook/osso-digital-system")
async def verify_webhook(request: Request):

    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return Response(content=challenge, media_type="text/plain")

    return Response(content="erro", status_code=403)


@router.post("/webhook/osso-digital-system")
async def receber_whatsapp(request: Request):

    data = await request.json()

    print("WEBHOOK RECEBIDO:")
    print(data)

    try:

        entry = data["entry"][0]
        change = entry["changes"][0]
        value = change["value"]

        if "messages" not in value:
            return {"status": "evento ignorado"}

        telefone = value["messages"][0]["from"]
        mensagem = value["messages"][0]["text"]["body"]

        print("Mensagem recebida:", mensagem)

        resposta = f"🔥 Tattoo Até os Ossos\n\nRecebi: {mensagem}"

        url = f"https://graph.facebook.com/v18.0/{PHONE_ID}/messages"

        payload = {
            "messaging_product": "whatsapp",
            "to": telefone,
            "type": "text",
            "text": {
                "body": resposta
            }
        }

        headers = {
            "Authorization": f"Bearer {WHATSAPP_TOKEN}",
            "Content-Type": "application/json"
        }

        r = requests.post(url, json=payload, headers=headers)

        print("Resposta enviada:", r.status_code, r.text)

    except Exception as e:
        print("ERRO:", e)

    return {"status": "ok"}