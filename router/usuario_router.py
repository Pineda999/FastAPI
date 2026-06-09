from fastapi import  APIRouter

router = APIRouter()

@router.get("/")
def mostrar_usuario():
    return "mostrar usuario"

@router.post("/")
def guardar_usuario():
    return "guardar usuario"