from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def mostrar_categoria():
    return "mostrar categoria"

@router.delete("/{id_categoria}")
def eliminar_categoria(id_categoria: int):
    return id_categoria