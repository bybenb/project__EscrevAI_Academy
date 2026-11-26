from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.correcao import IdiomaTexto


class CorrecaoPedido(BaseModel):
    texto: str = Field(min_length=1, max_length=20000)
    idioma: IdiomaTexto = IdiomaTexto.PT
    documento_id: int | None = None


class SugestaoResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    original: str
    corrigido: str
    tipo: str
    explicacao: str
    aceite: bool | None


class CorrecaoResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    idioma: IdiomaTexto
    texto_original: str
    texto_corrigido: str
    modelo_utilizado: str
    criado_em: datetime
    sugestoes: list[SugestaoResposta]


class CorrecaoListaResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    idioma: IdiomaTexto
    criado_em: datetime
    modelo_utilizado: str
    trecho: str