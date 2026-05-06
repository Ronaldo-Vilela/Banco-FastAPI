from fastapi import APIRouter, Depends, status

from src.schemas.conta import ContaIn
from src.security import login_required
from src.services.conta import ContaService
from src.services.transacao import TransacaoService
from src.views.conta import ContaOut, TransacaoOut

router = APIRouter(prefix="/contas", dependencies=[Depends(login_required)])

conta_service = ContaService()
tx_service = TransacaoService()


@router.get("/", response_model=list[ContaOut])
async def ler_contas(limit: int, skip: int = 0):
    return await conta_service.ler_todas(limit=limit, skip=skip)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=ContaOut)
async def criar_conta(conta: ContaIn):
    return await conta_service.criar(conta)


@router.get("/{id}/transacoes", response_model=list[TransacaoOut])
async def ler_transacoes_conta(id: int, limit: int, skip: int = 0):
    return await tx_service.ler_todas(conta_id=id, limit=limit, skip=skip)
