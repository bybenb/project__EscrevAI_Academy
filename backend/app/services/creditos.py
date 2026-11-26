from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import (
    TipoTransacao,
    TransacaoCredito,
    Utilizador,
)


def obter_saldo(utilizador: Utilizador) -> int:
    return utilizador.creditos


def consumir_credito(
    sessao: Session, utilizador: Utilizador, descricao: str
) -> TransacaoCredito:
    if utilizador.creditos <= 0:
        raise HTTPException(
            status_code=status.HTTP_402_PAYMENT_REQUIRED,
            detail="Sem créditos disponíveis. Adquire um plano em /planos.",
        )
    utilizador.creditos -= 1
    transacao = TransacaoCredito(
        utilizador_id=utilizador.id,
        tipo=TipoTransacao.CONSUMO,
        quantidade=-1,
        saldo_apos=utilizador.creditos,
        descricao=descricao,
    )
    sessao.add(transacao)
    sessao.commit()
    sessao.refresh(transacao)
    return transacao


def adicionar_creditos(
    sessao: Session,
    utilizador: Utilizador,
    quantidade: int,
    descricao: str,
    referencia: str | None = None,
) -> TransacaoCredito:
    if quantidade <= 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Quantidade deve ser positiva.",
        )
    utilizador.creditos += quantidade
    transacao = TransacaoCredito(
        utilizador_id=utilizador.id,
        tipo=TipoTransacao.ADMIN,
        quantidade=quantidade,
        saldo_apos=utilizador.creditos,
        descricao=descricao,
        referencia=referencia,
    )
    sessao.add(transacao)
    sessao.commit()
    sessao.refresh(transacao)
    return transacao


def listar_transacoes(
    sessao: Session, utilizador: Utilizador
) -> list[TransacaoCredito]:
    consulta = (
        select(TransacaoCredito)
        .where(TransacaoCredito.utilizador_id == utilizador.id)
        .order_by(TransacaoCredito.criado_em.desc())
        .limit(100)
    )
    return list(sessao.scalars(consulta))
