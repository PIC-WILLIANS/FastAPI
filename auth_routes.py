from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/")
async def autenticacao():
    return {"mensagem": "Você esta acessando a rota de autenticação"}