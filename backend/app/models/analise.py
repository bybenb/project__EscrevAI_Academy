import enum
from datetime import datetime

from sqlalchemy import (
    DateTime,
    Enum,
    Float,
    ForeignKey,
    Integer,
    JSON,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class EstadoTrabalho(str, enum.Enum):
    PENDENTE = "pendente"
    A_PROCESSAR = "a_processar"
    CONCLUIDO = "concluido"
    FALHADO = "falhado"


class ElementoTCC(str, enum.Enum):
    CAPA = "capa"
    RESUMO = "resumo"
    INTRODUCAO = "introducao"
    PROBLEMA = "problema"
    OBJETIVOS = "objetivos"
    JUSTIFICACAO = "justificacao"
    METODOLOGIA = "metodologia"
    DESENVOLVIMENTO = "desenvolvimento"
    CONCLUSAO = "conclusao"
    REFERENCIAS = "referencias"


class EstadoElemento(str, enum.Enum):
    ENCONTRADO = "encontrado"
    EM_FALTA = "em_falta"
    NECESSITA_REVISAO = "necessita_revisao"
    REQUER_HUMANO = "requer_humano"


class AnaliseTrabalho(Base):
    __tablename__ = "analises_trabalho"

    id: Mapped[int] = mapped_column(primary_key=True)
    documento_id: Mapped[int] = mapped_column(
        ForeignKey("documentos.id", ondelete="CASCADE"), nullable=False, index=True
    )
    utilizador_id: Mapped[int] = mapped_column(
        ForeignKey("utilizadores.id", ondelete="CASCADE"), nullable=False, index=True
    )
    estado: Mapped[EstadoTrabalho] = mapped_column(
        Enum(EstadoTrabalho, name="estado_trabalho"),
        default=EstadoTrabalho.PENDENTE,
        nullable=False,
    )
    mensagem_erro: Mapped[str | None] = mapped_column(Text, nullable=True)
    iniciado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    concluido_em: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    resultados: Mapped[list["ResultadoElemento"]] = relationship(
        back_populates="analise", cascade="all, delete-orphan"
    )


class ResultadoElemento(Base):
    __tablename__ = "resultados_elemento"

    id: Mapped[int] = mapped_column(primary_key=True)
    analise_id: Mapped[int] = mapped_column(
        ForeignKey("analises_trabalho.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    elemento: Mapped[ElementoTCC] = mapped_column(
        Enum(ElementoTCC, name="elemento_tcc"), nullable=False
    )
    estado: Mapped[EstadoElemento] = mapped_column(
        Enum(EstadoElemento, name="estado_elemento"), nullable=False
    )
    confianca: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)
    localizacao: Mapped[dict | None] = mapped_column(JSON, nullable=True)
    notas: Mapped[str | None] = mapped_column(Text, nullable=True)
    ordem: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    analise: Mapped["AnaliseTrabalho"] = relationship(back_populates="resultados")