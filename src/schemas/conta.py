from pydantic import BaseModel, PositiveFloat


class ContaIn(BaseModel):
    usuario_id: int
    saldo: PositiveFloat
