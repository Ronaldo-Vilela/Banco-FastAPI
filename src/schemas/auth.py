from pydantic import BaseModel


class LoginIn(BaseModel):
    usuario_id: int
