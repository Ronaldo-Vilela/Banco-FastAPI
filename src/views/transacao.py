from pydantic import AwareDatetime, BaseModel, NaiveDatetime, PositiveFloat


class TransacaoOut(BaseModel):
    id: int
    conta_id: int
    tipo: str
    valor: PositiveFloat
    data_hora: AwareDatetime | NaiveDatetime
