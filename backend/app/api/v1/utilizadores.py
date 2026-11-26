from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencias import obter_utilizador_actual
from app.db.sessao import obter_sessao
from app.models import Utilizador
from app.schemas.utilizador import InstituicaoResposta, UtilizadorResposta

router = APIRouter(prefix="/utilizadores", tags=["utilizadores"])


@router.get("/eu", response_model=UtilizadorResposta)
def obter_perfil(utilizador: Utilizador = Depends(obter_utilizador_actual)) -> Utilizador:
    return utilizador


@router.get("/eu/instituicao", response_model=InstituicaoResposta)
def obter_minha_instituicao(
    utilizador: Utilizador = Depends(obter_utilizador_actual),
) -> InstituicaoResposta:
    return utilizador.instituicao