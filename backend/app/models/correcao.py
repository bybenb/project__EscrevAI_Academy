import enum
from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class IdiomaTexto(str, enum.Enum):
    PT = "pt"
    EN = "en"


class Correcao(Base):
    __tablename__ = "correcoes"

    id: Mapped[int] = mapped_column(primary_key=True)
    utilizador_id: Mapped[int] = mapped_column(
        ForeignKey("utilizadores.id", ondelete="CASCADE"), nullable=False, index=True
    )
    documento_id: Mapped[int | None] = mapped_column(
        ForeignKey("documentos.id", ondelete="SET NULL"), nullable=True
    )
    idioma: Mapped[IdiomaTexto] = mapped_column(
        Enum(IdiomaTexto, name="idioma_texto"), nullable=False
    )
    texto_original: Mapped[str] = mapped_column(Text, nullable=False)
    texto_corrigido: Mapped[str] = mapped_column(Text, nullable=False)
    modelo_utilizado: Mapped[str] = mapped_column(String(120), nullable=False)
    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    sugestoes: Mapped[list["Sugestao"]] = relationship(
        back_populates="correcao", cascade="all, delete-orphan"
    )


class Sugestao(Base):
    __tablename__ = "sugestoes"

    id: Mapped[int] = mapped_column(primary_key=True)
    correcao_id: Mapped[int] = mapped_column(
        ForeignKey("correcoes.id", ondelete="CASCADE"), nullable=False, index=True
    )
    original: Mapped[str] = mapped_column(Text, nullable=False)
    corrigido: Mapped[str] = mapped_column(Text, nullable=False)
    tipo: Mapped[str] = mapped_column(String(40), nullable=False)
    explicacao: Mapped[str] = mapped_column(Text, nullable=False)
    aceite: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    ordem: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    correcao: Mapped["Correcao"] = relationship(back_populates="sugestoes")