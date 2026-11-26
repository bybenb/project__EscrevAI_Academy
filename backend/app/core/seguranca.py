from datetime import datetime, timedelta, timezone

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.configuracao import configuracao

contexto_hash = CryptContext(schemes=["bcrypt"], deprecated="auto")

LIMITE_BCRYPT_BYTES = 72


def _truncar_para_bcrypt(palavra_passe: str) -> str:
    codificada = palavra_passe.encode("utf-8")
    if len(codificada) <= LIMITE_BCRYPT_BYTES:
        return palavra_passe
    return codificada[:LIMITE_BCRYPT_BYTES].decode("utf-8", errors="ignore")


def gerar_hash_palavra_passe(palavra_passe: str) -> str:
    return contexto_hash.hash(_truncar_para_bcrypt(palavra_passe))


def verificar_palavra_passe(palavra_passe: str, hash_guardado: str) -> bool:
    return contexto_hash.verify(_truncar_para_bcrypt(palavra_passe), hash_guardado)


def criar_token_acesso(dados: dict) -> str:
    para_codificar = dados.copy()
    expiracao = datetime.now(timezone.utc) + timedelta(
        minutes=configuracao.MINUTOS_EXPIRACAO_TOKEN
    )
    para_codificar.update({"exp": expiracao})
    return jwt.encode(
        para_codificar,
        configuracao.SECRET_KEY,
        algorithm=configuracao.ALGORITMO_JWT,
    )


def decodificar_token(token: str) -> dict | None:
    try:
        return jwt.decode(
            token,
            configuracao.SECRET_KEY,
            algorithms=[configuracao.ALGORITMO_JWT],
        )
    except JWTError:
        return None