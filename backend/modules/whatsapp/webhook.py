from fastapi import APIRouter, Request, Response
import requests
import os

router = APIRouter()

VERIFY_TOKEN = os.getenv("VERIFY_TOKEN")
WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
PHONE_ID = os.getenv("WHATSAPP_PHONE_ID")


# =========================
# VERIFICAÇÃO DO WEBHOOK
# =========================

@router.get("/webhook/osso-digital-system")
async def verify_webhook(request: Request):

    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return Response(content=challenge, media_type="text/plain")

    return Response(content="Erro de verificação", status_code=403)


# =========================
# RECEBER MENSAGEM
# =========================

@router.post("/webhook/osso-digital-system")
async def receber_whatsapp(request: Request):

    data = await request.json()

    print("Webhook recebido:")
    print(data)

    try:

        value = data["entry"][0]["changes"][0]["value"]

        if "messages" not in value:
            return {"status": "ok"}

        msg = value["messages"][0]

        telefone = msg["from"]

        # tipo da mensagem
        tipo = msg["type"]

        if tipo == "text":
            mensagem = msg["text"]["body"]
        else:
            mensagem = f"[{tipo}]"

        print("Mensagem recebida:", mensagem)

        resposta = (
            "🔥 Tattoo Até os Ossos\n\n"
            "Recebi sua mensagem!\n\n"
            "Em breve responderei."
        )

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

        print("Resposta enviada:", r.status_code)
        print(r.text)

    except Exception as e:

        print("Erro no webhook:", e)

    return {"status": "ok"}