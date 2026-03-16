from fastapi import APIRouter
import uuid

router = APIRouter()

@router.post("/pagamento/sinal")
def gerar_pagamento(cliente:str,valor:float):

    link = f"https://checkout.infinitypay.io/{uuid.uuid4()}"

    return {
        "cliente":cliente,
        "valor":valor,
        "link_pagamento":link
    }

@router.post("/webhook/infinitypay")
def webhook_pagamento(status:str,cliente:str):

    if status == "pago":
        return {"status":"pagamento confirmado"}

    return {"status":"aguardando"}
