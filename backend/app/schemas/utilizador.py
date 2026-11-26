from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr

from app.models.utilizador import PerfilUtilizador


class UtilizadorResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    instituicao_id: int
    nome_completo: str
    email: EmailStr
    perfil: PerfilUtilizador
    activo: bool
    criado_em: datetime
    creditos: int


class InstituicaoResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nome: str
    sigla: str