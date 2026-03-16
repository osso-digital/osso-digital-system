from fastapi import APIRouter

router = APIRouter()

@router.post("/termo")
def gerar_termo(nome:str,cpf:str,procedimento:str):

    return {
        "nome":nome,
        "cpf":cpf,
        "procedimento":procedimento,
        "status":"termo registrado"
    }
