from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.seguranca import gerar_hash_palavra_passe, verificar_palavra_passe
from app.models import Instituicao, Utilizador
from app.schemas.autenticacao import RegistoPedido
from app.models import TipoTransacao, TransacaoCredito  # adiciona ao import existente

def registar_utilizador(sessao: Session, dados: RegistoPedido) -> Utilizador:
    existente = sessao.scalar(select(Utilizador).where(Utilizador.email == dados.email))
    if existente:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Já existe um utilizador com este email.",
        )

    instituicao = sessao.scalar(
        select(Instituicao).where(Instituicao.sigla == dados.sigla_instituicao.upper())
    )
    if instituicao is None:
        instituicao = Instituicao(
            nome=dados.nome_instituicao,
            sigla=dados.sigla_instituicao.upper(),
        )
        sessao.add(instituicao)
        sessao.flush()

    utilizador = Utilizador(
        instituicao_id=instituicao.id,
        nome_completo=dados.nome_completo,
        email=dados.email.lower(),
        hash_palavra_passe=gerar_hash_palavra_passe(dados.palavra_passe),
        perfil=dados.perfil,
        creditos=8,
    )
    sessao.add(utilizador)
    sessao.flush()

    sessao.add(
        TransacaoCredito(
            utilizador_id=utilizador.id,
            tipo=TipoTransacao.INICIAL,
            quantidade=8,
            saldo_apos=8,
            descricao="Créditos iniciais de boas-vindas.",
        )
    )
    sessao.commit()
    sessao.refresh(utilizador)
    return utilizador




def autenticar_utilizador(sessao: Session, email: str, palavra_passe: str) -> Utilizador:
    utilizador = sessao.scalar(select(Utilizador).where(Utilizador.email == email.lower()))
    if utilizador is None or not verificar_palavra_passe(palavra_passe, utilizador.hash_palavra_passe):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciais inválidas.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not utilizador.activo:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Conta desativada.",
        )
    return utilizador