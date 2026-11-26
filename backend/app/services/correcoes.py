from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.ai import obter_provedor
from app.models import Correcao, Sugestao, Utilizador
from app.schemas.correcao import CorrecaoPedido


def criar_correcao(
    sessao: Session, utilizador: Utilizador, dados: CorrecaoPedido
) -> Correcao:
    try:
        resultado = obter_provedor().corrigir_texto(dados.texto, dados.idioma.value)
    except Exception as erro:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Falha na API de IA: {erro.__class__.__name__}: {erro}",
        )

    correcao = Correcao(
        utilizador_id=utilizador.id,
        documento_id=dados.documento_id,
        idioma=dados.idioma,
        texto_original=dados.texto,
        texto_corrigido=resultado.texto_corrigido,
        modelo_utilizado="openai/gpt-oss-20b",
    )
    sessao.add(correcao)
    sessao.flush()

    for indice, sugestao in enumerate(resultado.sugestoes):
        sessao.add(
            Sugestao(
                correcao_id=correcao.id,
                original=sugestao.original,
                corrigido=sugestao.corrigido,
                tipo=sugestao.tipo,
                explicacao=sugestao.explicacao,
                ordem=indice,
            )
        )

    sessao.commit()
    sessao.refresh(correcao)
    return correcao


def listar_correcoes(sessao: Session, utilizador: Utilizador) -> list[Correcao]:
    consulta = (
        select(Correcao)
        .where(Correcao.utilizador_id == utilizador.id)
        .order_by(Correcao.criado_em.desc())
        .limit(50)
    )
    return list(sessao.scalars(consulta))


def obter_correcao(
    sessao: Session, utilizador: Utilizador, correcao_id: int
) -> Correcao:
    consulta = (
        select(Correcao)
        .where(
            Correcao.id == correcao_id,
            Correcao.utilizador_id == utilizador.id,
        )
        .options(selectinload(Correcao.sugestoes))
    )
    correcao = sessao.scalar(consulta)
    if correcao is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Correção não encontrada.",
        )
    return correcao


def marcar_sugestao(
    sessao: Session,
    utilizador: Utilizador,
    correcao_id: int,
    sugestao_id: int,
    aceite: bool,
) -> Sugestao:
    correcao = obter_correcao(sessao, utilizador, correcao_id)
    sugestao = next((s for s in correcao.sugestoes if s.id == sugestao_id), None)
    if sugestao is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sugestão não encontrada.",
        )
    sugestao.aceite = aceite
    sessao.commit()
    sessao.refresh(sugestao)
    return sugestao