from enum import Enum

from pydantic import BaseModel, PositiveFloat


class TipoTransacao(Enum):
    DEPOSITO = "deposito"
    SAQUE = "saque"


class TransacaoIn(BaseModel):
    conta_id: int
    tipo: TipoTransacao
    valor: PositiveFloat

    class Config:
        use_enum_values = True
