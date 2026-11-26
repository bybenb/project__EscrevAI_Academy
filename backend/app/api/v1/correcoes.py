from fastapi import APIRouter, Body, Depends, status
from sqlalchemy.orm import Session

from app.core.dependencias import obter_utilizador_actual
from app.db.sessao import obter_sessao
from app.models import Utilizador
from app.schemas.correcao import (
    CorrecaoListaResposta,
    CorrecaoPedido,
    CorrecaoResposta,
    SugestaoResposta,
)
from app.services import correcoes as servico

router = APIRouter(prefix="/correcoes", tags=["correcoes"])


@router.post(
    "",
    response_model=CorrecaoResposta,
    status_code=status.HTTP_201_CREATED,
)
def criar(
    dados: CorrecaoPedido,
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> CorrecaoResposta:
    correcao = servico.criar_correcao(sessao, utilizador, dados)
    return CorrecaoResposta.model_validate(correcao)


@router.get("", response_model=list[CorrecaoListaResposta])
def listar(
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> list[CorrecaoListaResposta]:
    lista = servico.listar_correcoes(sessao, utilizador)
    return [
        CorrecaoListaResposta(
            id=c.id,
            idioma=c.idioma,
            criado_em=c.criado_em,
            modelo_utilizado=c.modelo_utilizado,
            trecho=c.texto_original[:120] + ("..." if len(c.texto_original) > 120 else ""),
        )
        for c in lista
    ]


@router.get("/{correcao_id}", response_model=CorrecaoResposta)
def detalhe(
    correcao_id: int,
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> CorrecaoResposta:
    correcao = servico.obter_correcao(sessao, utilizador, correcao_id)
    return CorrecaoResposta.model_validate(correcao)


@router.patch(
    "/{correcao_id}/sugestoes/{sugestao_id}",
    response_model=SugestaoResposta,
)
def marcar(
    correcao_id: int,
    sugestao_id: int,
    aceite: bool = Body(..., embed=True),
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> SugestaoResposta:
    sugestao = servico.marcar_sugestao(
        sessao, utilizador, correcao_id, sugestao_id, aceite
    )
    return SugestaoResposta.model_validate(sugestao)
