import os

pastas = [
    "backend",
    "engine",
    "ia",
    "templates",
    "automations",
    "database"
]

arquivos = {
"backend/crm.py": """
import sqlite3

DB = "ossodigital.db"

def salvar_lead(nome, telefone, mensagem):

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO leads (nome, telefone, mensagem) VALUES (?,?,?)",
        (nome, telefone, mensagem)
    )

    conn.commit()
    conn.close()
""",

"templates/dashboard.html": """
<!DOCTYPE html>
<html>
<head>
<title>OSSO Digital System</title>
</head>

<body>

<h1>Leads do Estúdio</h1>

<table border="1">

<tr>
<th>ID</th>
<th>Nome</th>
<th>Telefone</th>
<th>Mensagem</th>
</tr>

{% for lead in leads %}

<tr>
<td>{{lead[0]}}</td>
<td>{{lead[1]}}</td>
<td>{{lead[2]}}</td>
<td>{{lead[3]}}</td>
</tr>

{% endfor %}

</table>

</body>
</html>
""",

"engine/bonnie_engine.py": """
def calcular_orcamento(ideia):

    base = 200

    if "dragao" in ideia:
        base += 300

    if "fechamento" in ideia:
        base += 800

    return base
""",

"ia/bone_agent.py": """
def responder_cliente(pergunta):

    if "preco" in pergunta.lower():
        return "Posso te passar um valor aproximado. Qual tamanho da tattoo?"

    return "Me conte mais sobre sua ideia de tattoo."
"""
}

print("Criando pastas...")

for pasta in pastas:
    os.makedirs(pasta, exist_ok=True)

print("Criando arquivos...")

for caminho, conteudo in arquivos.items():

    with open(caminho,"w",encoding="utf8") as f:
        f.write(conteudo)

print("✔ Estrutura OSSO Digital criada com sucesso")