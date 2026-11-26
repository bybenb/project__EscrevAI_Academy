import enum
from datetime import datetime

from sqlalchemy import Boolean, DateTime, Enum, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class PerfilUtilizador(str, enum.Enum):
    ADMIN_GERAL = "admin_geral"
    ADMIN_INSTITUICAO = "admin_instituicao"
    ORIENTADOR = "orientador"
    ESTUDANTE = "estudante"
    UTILIZADOR = "utilizador"


class Utilizador(Base):
    __tablename__ = "utilizadores"

    id: Mapped[int] = mapped_column(primary_key=True)
    instituicao_id: Mapped[int] = mapped_column(
        ForeignKey("instituicoes.id", ondelete="CASCADE"), nullable=False, index=True
    )
    nome_completo: Mapped[str] = mapped_column(String(200), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    hash_palavra_passe: Mapped[str] = mapped_column(String(255), nullable=False)
    perfil: Mapped[PerfilUtilizador] = mapped_column(
        Enum(PerfilUtilizador, name="perfil_utilizador"),
        default=PerfilUtilizador.UTILIZADOR,
        nullable=False,
    )
    activo: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    creditos: Mapped[int] = mapped_column(
        Integer, nullable=False, default=8, server_default="8"
    )
    criado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    instituicao: Mapped["Instituicao"] = relationship(back_populates="utilizadores")