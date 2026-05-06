from databases.interfaces import Record

from src.database import database
from src.models.conta import contas
from src.schemas.conta import ContaIn


class ContaService:
    async def ler_todas(self, limit: int, skip: int = 0) -> list[Record]:
        query = contas.select().limit(limit).offset(skip)
        return await database.fetch_all(query)

    async def criar(self, conta: ContaIn) -> Record:
        command = contas.insert().values(usuario_id=conta.usuario_id, saldo=conta.saldo)
        conta_id = await database.execute(command)

        query = contas.select().where(contas.c.id == conta_id)
        return await database.fetch_one(query)
