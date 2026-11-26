from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.models.analise import (
    ElementoTCC,
    EstadoElemento,
    EstadoTrabalho,
)


class ResultadoElementoResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    elemento: ElementoTCC
    estado: EstadoElemento
    confianca: float
    localizacao: dict | None
    notas: str | None


class AnaliseResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    documento_id: int
    estado: EstadoTrabalho
    mensagem_erro: str | None
    iniciado_em: datetime
    concluido_em: datetime | None
    resultados: list[ResultadoElementoResposta]


class AnaliseListaResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    documento_id: int
    estado: EstadoTrabalho
    iniciado_em: datetime
    total_resultados: int
    total_encontrados: int