from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db.sessao import obter_sessao

router = APIRouter(tags=["saude"])


@router.get("/saude")
def verificar_saude(sessao: Session = Depends(obter_sessao)) -> dict:
    try:
        sessao.execute(text("SELECT 1"))
        estado_bd = "ok"
    except Exception as erro:
        estado_bd = f"erro: {erro.__class__.__name__}"

    return {
        "estado": "ok",
        "produto": "EscrevAI Academic",
        "versao": "0.1.0",
        "base_dados": estado_bd,
    }