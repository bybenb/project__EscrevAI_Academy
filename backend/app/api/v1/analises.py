from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.dependencias import obter_utilizador_actual
from app.db.sessao import obter_sessao
from app.models import Utilizador
from app.schemas.analise import AnaliseListaResposta, AnaliseResposta
from app.services import analise as servico

router = APIRouter(prefix="/analises", tags=["analises"])


@router.post(
    "/documentos/{documento_id}",
    response_model=AnaliseResposta,
    status_code=status.HTTP_201_CREATED,
)
def iniciar(
    documento_id: int,
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> AnaliseResposta:
    analise = servico.criar_analise(sessao, utilizador, documento_id)
    return AnaliseResposta.model_validate(analise)


@router.get("", response_model=list[AnaliseListaResposta])
def listar(
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> list[AnaliseListaResposta]:
    lista = servico.listar_analises(sessao, utilizador)
    return [
        AnaliseListaResposta(
            id=a.id,
            documento_id=a.documento_id,
            estado=a.estado,
            iniciado_em=a.iniciado_em,
            total_resultados=len(a.resultados),
            total_encontrados=sum(
                1 for r in a.resultados if r.estado.value == "encontrado"
            ),
        )
        for a in lista
    ]


@router.get("/{analise_id}", response_model=AnaliseResposta)
def detalhe(
    analise_id: int,
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> AnaliseResposta:
    analise = servico.obter_analise(sessao, utilizador, analise_id)
    return AnaliseResposta.model_validate(analise)