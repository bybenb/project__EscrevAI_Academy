from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1 import (
    analises,
    autenticacao,
    correcoes,
    documentos,
    relatorios,
    saude,
    utilizadores,
    creditos,
)
from app.core.configuracao import configuracao



  # no import existente





aplicacao = FastAPI(
    title="EscrevAI Academic API",
    description="Plataforma de correção textual e análise académica",
    version="0.1.0",
)

aplicacao.add_middleware(
    CORSMiddleware,
    allow_origins=configuracao.origens_cors_lista,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

aplicacao.include_router(saude.router, prefix="/api/v1")
aplicacao.include_router(autenticacao.router, prefix="/api/v1")
aplicacao.include_router(utilizadores.router, prefix="/api/v1")
aplicacao.include_router(documentos.router, prefix="/api/v1")
aplicacao.include_router(correcoes.router, prefix="/api/v1")
aplicacao.include_router(analises.router, prefix="/api/v1")
aplicacao.include_router(creditos.router, prefix="/api/v1")
aplicacao.include_router(relatorios.router, prefix="/api/v1")


@aplicacao.get("/")
def raiz() -> dict:
    return {"mensagem": "EscrevAI Academic API", "docs": "/docs"}

