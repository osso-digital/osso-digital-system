import os

print("Criando estrutura...")

pastas = [
    "ia",
    "engine",
]

for p in pastas:
    os.makedirs(p, exist_ok=True)


open("ia/openai_agent.py","w").write("""

from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def responder_cliente(mensagem):

    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":"Você atende clientes de um estúdio de tatuagem."},
            {"role":"user","content":mensagem}
        ]
    )

    return completion.choices[0].message.content

""")

open("engine/orcamento_engine.py","w").write("""

def calcular_orcamento(texto):

    preco = 200

    if "costela" in texto:
        preco += 150

    if "colorida" in texto:
        preco += 200

    if "fechamento" in texto:
        preco += 800

    return preco

""")

print("Sistema criado.")