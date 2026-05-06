from pydantic import AwareDatetime, BaseModel, NaiveDatetime, PositiveFloat


class ContaOut(BaseModel):
    id: int
    usuario_id: int
    saldo: float
    criado_em: AwareDatetime | NaiveDatetime


class TransacaoOut(BaseModel):
    id: int
    conta_id: int
    tipo: str
    valor: PositiveFloat
    data_hora: AwareDatetime | NaiveDatetime
