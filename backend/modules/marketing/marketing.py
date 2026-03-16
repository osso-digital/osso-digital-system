from fastapi import APIRouter

router = APIRouter()

@router.post("/marketing/post")
def gerar_post(tema:str):

    return {
        "post":f"Post criado automaticamente sobre {tema}"
    }
