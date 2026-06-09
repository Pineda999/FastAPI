from router.usuario_router import router as usuario_router
from router.categoria_router import router as categoria_router
from fastapi import FastAPI

app = FastAPI()


app.include_router(usuario_router, prefix="/usuario", tags=["usuario"])
app.include_router(categoria_router, prefix="/categoria", tags=["categoria"])