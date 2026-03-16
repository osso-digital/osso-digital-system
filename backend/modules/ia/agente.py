from fastapi import APIRouter
import os
from openai import OpenAI
from backend.modules.google_calendar.agenda_check import verificar_disponibilidade

router = APIRouter()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@router.post("/ai/responder")
def responder(pergunta: str):

    # verifica agenda
    horarios = verificar_disponibilidade()

    contexto = f"""
    Você é um assistente de um estúdio de tatuagem chamado Tattoo Até os Ossos.

    Horários livres hoje:
    {horarios}

    Ajude o cliente a:
    - enviar referência
    - escolher horário
    - explicar sinal para reserva
    """

    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": contexto},
            {"role": "user", "content": pergunta}
        ]
    )

    texto = resposta.choices[0].message.content

    return {
        "resposta": texto
    }