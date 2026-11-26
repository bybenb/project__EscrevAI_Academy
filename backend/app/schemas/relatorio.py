from datetime import datetime
from pydantic import BaseModel, ConfigDict
from app.models.relatorio import TipoRelatorio


class RelatorioListaResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    tipo: TipoRelatorio
    titulo: str
    criado_em: datetime
    documento_id: int | None


class RelatorioResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    tipo: TipoRelatorio
    titulo: str
    payload: dict
    criado_em: datetime
    documento_id: int | None
    correcao_id: int | None
    analise_id: int | None


class GerarRelatorioPedido(BaseModel):
    correcao_id: int | None = None
    analise_id: int | None = None