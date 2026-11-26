from pydantic import BaseModel, EmailStr, Field

from app.models.utilizador import PerfilUtilizador


class RegistoPedido(BaseModel):
    nome_instituicao: str = Field(min_length=2, max_length=200)
    sigla_instituicao: str = Field(min_length=2, max_length=20)
    nome_completo: str = Field(min_length=2, max_length=200)
    email: EmailStr
    palavra_passe: str = Field(min_length=8, max_length=128)
    perfil: PerfilUtilizador = PerfilUtilizador.UTILIZADOR


class LoginPedido(BaseModel):
    email: EmailStr
    palavra_passe: str


class TokenResposta(BaseModel):
    token_acesso: str
    tipo_token: str = "bearer"