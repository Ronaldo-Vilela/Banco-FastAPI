from databases.interfaces import Record

from src.database import database
from src.exceptions import ContaNaoEncontradaErro, ErroNegocio
from src.models.conta import contas
from src.models.transacao import TipoTransacao, transacoes
from src.schemas.transacao import TransacaoIn


class TransacaoService:
    async def ler_todas(self, conta_id: int, limit: int, skip: int = 0) -> list[Record]:
        query = transacoes.select().where(transacoes.c.conta_id == conta_id).limit(limit).offset(skip)
        return await database.fetch_all(query)

    @database.transaction()
    async def criar(self, transacao: TransacaoIn) -> Record:
        query = contas.select().where(contas.c.id == transacao.conta_id)
        conta = await database.fetch_one(query)
        if not conta:
            raise ContaNaoEncontradaErro

        if transacao.tipo == TipoTransacao.SAQUE:
            saldo = float(conta.saldo) - transacao.valor
            if saldo < 0:
                raise ErroNegocio("Operação não realizada devido à falta de saldo")
        else:
            saldo = float(conta.saldo) + transacao.valor

        # Criar registro de transação
        transacao_id = await self.__registrar_transacao(transacao)
        # Atualizar saldo da conta
        await self.__atualizar_saldo_conta(transacao.conta_id, saldo)

        query = transacoes.select().where(transacoes.c.id == transacao_id)
        return await database.fetch_one(query)

    async def __atualizar_saldo_conta(self, conta_id: int, saldo: float) -> None:
        command = contas.update().where(contas.c.id == conta_id).values(saldo=saldo)
        await database.execute(command)

    async def __registrar_transacao(self, transacao: TransacaoIn) -> int:
        command = transacoes.insert().values(
            conta_id=transacao.conta_id,
            tipo=transacao.tipo,
            valor=transacao.valor,
        )
        return await database.execute(command)
