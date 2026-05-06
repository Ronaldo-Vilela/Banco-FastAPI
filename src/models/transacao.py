from enum import Enum

import sqlalchemy as sa

from src.database import metadata


class TipoTransacao(str, Enum):
    DEPOSITO = "deposito"
    SAQUE = "saque"


transacoes = sa.Table(
    "transacoes",
    metadata,
    sa.Column("id", sa.Integer, primary_key=True),
    sa.Column("conta_id", sa.Integer, sa.ForeignKey("contas.id"), nullable=False),
    sa.Column("tipo", sa.Enum(TipoTransacao, name="tipos_transacao"), nullable=False),
    sa.Column("valor", sa.Numeric(10, 2), nullable=False),
    sa.Column("data_hora", sa.TIMESTAMP(timezone=True), default=sa.func.now()),
)
