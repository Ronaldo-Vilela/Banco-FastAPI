from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.controllers import auth, conta, transacao
from src.database import database
from src.exceptions import ContaNaoEncontradaErro, ErroNegocio


@asynccontextmanager
async def lifespan(app: FastAPI):
    await database.connect()
    yield
    await database.disconnect()


tags_metadata = [
    {
        "name": "auth",
        "description": "Operações de autenticação.",
    },
    {
        "name": "conta",
        "description": "Operações para manutenção de contas.",
    },
    {
        "name": "transacao",
        "description": "Operações para manutenção de transações.",
    },
]


app = FastAPI(
    title="API de Transações",
    version="1.0.0",
    summary="Microsserviço para manter operações de saque e depósito em contas correntes.",
    description="""
A API de Transações é o microsserviço para registro de transações em contas correntes. 💸💰

## Conta

* **Criar contas**.
* **Listar contas**.
* **Listar transações de uma conta pelo ID**.

## Transação

* **Criar transações**.
""",
    openapi_tags=tags_metadata,
    redoc_url=None,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, tags=["auth"])
app.include_router(conta.router, tags=["conta"])
app.include_router(transacao.router, tags=["transacao"])


@app.exception_handler(ContaNaoEncontradaErro)
async def conta_nao_encontrada_erro_handler(request: Request, exc: ContaNaoEncontradaErro):
    return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"detail": "Conta não encontrada."})


@app.exception_handler(ErroNegocio)
async def erro_negocio_handler(request: Request, exc: ErroNegocio):
    return JSONResponse(status_code=status.HTTP_409_CONFLICT, content={"detail": str(exc)})
