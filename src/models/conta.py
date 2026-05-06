import sqlalchemy as sa

from src.database import metadata

contas = sa.Table(
    "contas",
    metadata,
    sa.Column("id", sa.Integer, primary_key=True),
    sa.Column("usuario_id", sa.Integer, nullable=False, index=True),
    sa.Column("saldo", sa.Numeric(10, 2), nullable=False, default=0),
    sa.Column("criado_em", sa.TIMESTAMP(timezone=True), default=sa.func.now()),
)
