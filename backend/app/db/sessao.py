from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.configuracao import configuracao

motor = create_engine(
    configuracao.DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=300,
)

FabricaSessao = sessionmaker(bind=motor, autoflush=False, autocommit=False)


def obter_sessao() -> Generator[Session, None, None]:
    sessao = FabricaSessao()
    try:
        yield sessao
    finally:
        sessao.close()