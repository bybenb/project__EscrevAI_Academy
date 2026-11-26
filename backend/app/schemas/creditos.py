from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.models.transacao_credito import TipoTransacao


class TransacaoResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    tipo: TipoTransacao
    quantidade: int
    saldo_apos: int
    descricao: str | None
    referencia: str | None
    criado_em: datetime


class SaldoResposta(BaseModel):
    creditos: int
    limite_inicial: int