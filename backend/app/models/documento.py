import enum
from datetime import datetime

from sqlalchemy import (
    DateTime,
    Enum,
    ForeignKey,
    Integer,
    JSON,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class EstadoDocumento(str, enum.Enum):
    CARREGADO = "carregado"
    A_PROCESSAR = "a_processar"
    PRONTO = "pronto"
    FALHADO = "falhado"


class Documento(Base):
    __tablename__ = "documentos"

    id: Mapped[int] = mapped_column(primary_key=True)
    utilizador_id: Mapped[int] = mapped_column(
        ForeignKey("utilizadores.id", ondelete="CASCADE"), nullable=False, index=True
    )
    instituicao_id: Mapped[int] = mapped_column(
        ForeignKey("instituicoes.id", ondelete="CASCADE"), nullable=False, index=True
    )
    nome_ficheiro: Mapped[str] = mapped_column(String(255), nullable=False)
    tipo_mime: Mapped[str] = mapped_column(String(120), nullable=False)
    tamanho_bytes: Mapped[int] = mapped_column(Integer, nullable=False)
    caminho_armazenamento: Mapped[str] = mapped_column(String(500), nullable=False)
    estado: Mapped[EstadoDocumento] = mapped_column(
        Enum(EstadoDocumento, name="estado_documento"),
        default=EstadoDocumento.CARREGADO,
        nullable=False,
    )
    mensagem_erro: Mapped[str | None] = mapped_column(Text, nullable=True)
    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    versoes: Mapped[list["VersaoDocumento"]] = relationship(
        back_populates="documento", cascade="all, delete-orphan"
    )


class VersaoDocumento(Base):
    __tablename__ = "versoes_documento"

    id: Mapped[int] = mapped_column(primary_key=True)
    documento_id: Mapped[int] = mapped_column(
        ForeignKey("documentos.id", ondelete="CASCADE"), nullable=False, index=True
    )
    numero_versao: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    texto_extraido: Mapped[str] = mapped_column(Text, nullable=False)
    mapa_paginas: Mapped[list] = mapped_column(JSON, nullable=False, default=list)
    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    documento: Mapped["Documento"] = relationship(back_populates="versoes")

