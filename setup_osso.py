import os
import subprocess
from pathlib import Path

print("🚀 Criando OSSO Digital System...")

# ----------------------------
# Estrutura de pastas
# ----------------------------

folders = [
    "backend",
    "database",
    "dashboard",
    "ia",
    "whatsapp"
]

for folder in folders:
    Path(folder).mkdir(parents=True, exist_ok=True)

print("📁 Estrutura de pastas criada")

# ----------------------------
# Criar main.py
# ----------------------------

main_code = """
from fastapi import FastAPI
from backend.crm import criar_cliente

app = FastAPI(title="OSSO Digital System")

@app.get("/")
def home():
    return {"status": "OSSO Digital System rodando"}

@app.get("/health")
def health():
    return {"api": "online"}

@app.post("/lead")
def novo_lead(nome: str, telefone: str, ideia: str):

    cliente = criar_cliente(nome, telefone, ideia)

    return {
        "status": "lead registrado",
        "cliente": cliente
    }
"""

with open("main.py", "w") as f:
    f.write(main_code)

print("⚙️ main.py criado")

# ----------------------------
# Criar CRM
# ----------------------------

crm_code = """
clientes = []

def criar_cliente(nome, telefone, ideia):
    cliente = {
        "nome": nome,
        "telefone": telefone,
        "ideia": ideia
    }

    clientes.append(cliente)

    return cliente
"""

with open("backend/crm.py", "w") as f:
    f.write(crm_code)

print("👥 CRM criado")

# ----------------------------
# Criar requirements.txt
# ----------------------------

requirements = """
fastapi
uvicorn
psycopg2-binary
python-dotenv
"""

with open("requirements.txt", "w") as f:
    f.write(requirements)

print("📦 requirements.txt criado")

print("✅ Estrutura inicial criada com sucesso!")
print("")
print("Agora execute:")
print("python -m venv venv")
print("venv\\Scripts\\activate  (Windows)")
print("ou source venv/bin/activate (Linux)")
print("pip install -r requirements.txt")
print("uvicorn main:app --reload")