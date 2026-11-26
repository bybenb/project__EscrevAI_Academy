from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencias import obter_utilizador_actual
from app.db.sessao import obter_sessao
from app.models import Utilizador
from app.schemas.creditos import SaldoResposta, TransacaoResposta
from app.services import creditos as servico

router = APIRouter(prefix="/creditos", tags=["creditos"])


@router.get("", response_model=SaldoResposta)
def saldo(utilizador: Utilizador = Depends(obter_utilizador_actual)) -> SaldoResposta:
    return SaldoResposta(creditos=utilizador.creditos, limite_inicial=8)


@router.get("/transacoes", response_model=list[TransacaoResposta])
def transacoes(
    sessao: Session = Depends(obter_sessao),
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> list[TransacaoResposta]:
    return [TransacaoResposta.model_validate(t) for t in servico.listar_transacoes(sessao, utilizador)]

