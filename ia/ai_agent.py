

from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def responder_cliente(texto):

    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"Você atende clientes de um estúdio de tatuagem."},
            {"role":"user","content":texto}
        ]
    )

    return resposta.choices[0].message.content

