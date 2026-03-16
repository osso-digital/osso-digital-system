from fastapi import APIRouter
import sqlite3

router = APIRouter()

@router.post("/financeiro")
def registrar(cliente:str,valor:float,tipo:str):

    conn = sqlite3.connect("ossodigital.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO financeiro(cliente,valor,tipo)
    VALUES(?,?,?)
    """,(cliente,valor,tipo))

    conn.commit()
    conn.close()

    return {"status":"financeiro registrado"}

@router.get("/financeiro")
def listar():

    conn = sqlite3.connect("ossodigital.db")
    cursor = conn.cursor()

    cursor.execute("SELECT cliente,valor,tipo,data FROM financeiro")

    dados = cursor.fetchall()

    conn.close()

    return dados
