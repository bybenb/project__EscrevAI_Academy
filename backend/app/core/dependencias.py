from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.core.seguranca import decodificar_token
from app.db.sessao import obter_sessao
from app.models import Utilizador

esquema_bearer = HTTPBearer(auto_error=False)


def obter_utilizador_actual(
    credenciais: HTTPAuthorizationCredentials | None = Depends(esquema_bearer),
    sessao: Session = Depends(obter_sessao),
) -> Utilizador:
    if credenciais is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token em falta.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    dados = decodificar_token(credenciais.credentials)
    if dados is None or "sub" not in dados:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido ou expirado.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    utilizador = sessao.get(Utilizador, int(dados["sub"]))
    if utilizador is None or not utilizador.activo:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Utilizador não encontrado ou inactivo.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return utilizador