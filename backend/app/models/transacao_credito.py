import enum
from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class TipoTransacao(str, enum.Enum):
    INICIAL = "inicial"
    CONSUMO = "consumo"
    ADMIN = "admin"
    REEMBOLSO = "reembolso"


class TransacaoCredito(Base):
    __tablename__ = "transacoes_credito"

    id: Mapped[int] = mapped_column(primary_key=True)
    utilizador_id: Mapped[int] = mapped_column(
        ForeignKey("utilizadores.id", ondelete="CASCADE"), nullable=False, index=True
    )
    tipo: Mapped[TipoTransacao] = mapped_column(
        Enum(TipoTransacao, name="tipo_transacao"), nullable=False
    )
    quantidade: Mapped[int] = mapped_column(Integer, nullable=False)
    saldo_apos: Mapped[int] = mapped_column(Integer, nullable=False)
    descricao: Mapped[str | None] = mapped_column(Text, nullable=True)
    referencia: Mapped[str | None] = mapped_column(String(120), nullable=True)
    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )