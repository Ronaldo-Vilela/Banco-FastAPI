from fastapi import APIRouter, Depends, status

from src.schemas.transacao import TransacaoIn
from src.security import login_required
from src.services.transacao import TransacaoService
from src.views.transacao import TransacaoOut

router = APIRouter(prefix="/transacoes", dependencies=[Depends(login_required)])

service = TransacaoService()


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=TransacaoOut)
async def criar_transacao(transacao: TransacaoIn):
    return await service.criar(transacao)
