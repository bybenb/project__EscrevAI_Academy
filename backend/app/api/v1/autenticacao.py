from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.dependencias import obter_utilizador_actual
from app.core.seguranca import criar_token_acesso
from app.db.sessao import obter_sessao
from app.models import Utilizador
from app.schemas.autenticacao import LoginPedido, RegistoPedido, TokenResposta
from app.schemas.utilizador import UtilizadorResposta
from app.services.autenticacao import autenticar_utilizador, registar_utilizador

router = APIRouter(prefix="/autenticacao", tags=["autenticacao"])


@router.post(
    "/registo",
    response_model=TokenResposta,
    status_code=status.HTTP_201_CREATED,
)
def registar(dados: RegistoPedido, sessao: Session = Depends(obter_sessao)) -> TokenResposta:
    utilizador = registar_utilizador(sessao, dados)
    token = criar_token_acesso({"sub": str(utilizador.id)})
    return TokenResposta(token_acesso=token)


@router.post("/login", response_model=TokenResposta)
def login(dados: LoginPedido, sessao: Session = Depends(obter_sessao)) -> TokenResposta:
    utilizador = autenticar_utilizador(sessao, dados.email, dados.palavra_passe)
    token = criar_token_acesso({"sub": str(utilizador.id)})
    return TokenResposta(token_acesso=token)


@router.get("/eu", response_model=UtilizadorResposta)
def eu(utilizador: Utilizador = Depends(obter_utilizador_actual)) -> Utilizador:
    return utilizador