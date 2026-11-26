from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.models.documento import EstadoDocumento


class DocumentoResposta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nome_ficheiro: str
    tipo_mime: str
    tamanho_bytes: int
    estado: EstadoDocumento
    mensagem_erro: str | None
    criado_em: datetime


class DocumentoDetalheResposta(DocumentoResposta):
    texto_extraido: str | None = None
    mapa_paginas: list | None = None


class ListaDocumentosResposta(BaseModel):
    total: int
    items: list[DocumentoResposta]