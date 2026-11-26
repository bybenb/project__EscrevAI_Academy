from typing import Protocol

from pydantic import BaseModel


class SugestaoIA(BaseModel):
    original: str
    corrigido: str
    tipo: str
    explicacao: str


class RespostaCorrecaoIA(BaseModel):
    texto_corrigido: str
    sugestoes: list[SugestaoIA]


class ProvedorIA(Protocol):
    def corrigir_texto(self, texto: str, idioma: str) -> RespostaCorrecaoIA: ...
    