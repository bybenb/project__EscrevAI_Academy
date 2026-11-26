import enum
from datetime import datetime

from sqlalchemy import (
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    JSON,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class TipoRelatorio(str, enum.Enum):
    CORRECAO = "correcao"
    ANALISE = "analise"
    COMBINADO = "combinado"


class Relatorio(Base):
    __tablename__ = "relatorios"

    id: Mapped[int] = mapped_column(primary_key=True)
    utilizador_id: Mapped[int] = mapped_column(
        ForeignKey("utilizadores.id", ondelete="CASCADE"), nullable=False, index=True
    )
    documento_id: Mapped[int | None] = mapped_column(
        ForeignKey("documentos.id", ondelete="SET NULL"), nullable=True
    )
    correcao_id: Mapped[int | None] = mapped_column(
        ForeignKey("correcoes.id", ondelete="SET NULL"), nullable=True
    )
    analise_id: Mapped[int | None] = mapped_column(
        ForeignKey("analises_trabalho.id", ondelete="SET NULL"), nullable=True
    )
    tipo: Mapped[TipoRelatorio] = mapped_column(
        Enum(TipoRelatorio, name="tipo_relatorio"), nullable=False
    )
    titulo: Mapped[str] = mapped_column(String(200), nullable=False)
    payload: Mapped[dict] = mapped_column(JSON, nullable=False)
    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )