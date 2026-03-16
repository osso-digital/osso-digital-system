from fastapi import APIRouter
import sqlite3

router = APIRouter()

@router.post("/agenda")
def criar_agenda(cliente:str,data:str,horario:str,tatuagem:str):

    conn = sqlite3.connect("ossodigital.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO agenda(cliente,data,horario,tatuagem)
    VALUES(?,?,?,?)
    """,(cliente,data,horario,tatuagem))

    conn.commit()
    conn.close()

    return {"status":"agenda criada"}

@router.get("/agenda")
def listar_agenda():

    conn = sqlite3.connect("ossodigital.db")
    cursor = conn.cursor()

    cursor.execute("SELECT cliente,data,horario,tatuagem FROM agenda")

    dados = cursor.fetchall()

    conn.close()

    return dados
